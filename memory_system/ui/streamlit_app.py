import sys
from pathlib import Path
# Add the parent directory of this file (i.e., the project root) to sys.path
# so that `memory_system` can be imported as a package.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import os
# Set Streamlit server configuration from environment variables
os.environ.setdefault("STREAMLIT_SERVER_PORT", os.getenv("PORT", "8501"))
os.environ.setdefault("STREAMLIT_SERVER_ADDRESS", os.getenv("STREAMLIT_SERVER_ADDRESS", "0.0.0.0"))

import streamlit as st
from memory_system.memory_layer import MemoryLayer
from memory_system.mock_services import (
    MockRetrievalLayer,
    MockReflectionLayer,
    MockGovernanceLayer,
    MockContextLayer,
)
from memory_system.llm import LLMService

print("Streamlit app starting...")  # Debug line

# Initialize services (singleton per session)
if "services" not in st.session_state:
    memory = MemoryLayer()
    st.session_state.services = {
        "memory": memory,
        "retrieval": MockRetrievalLayer(memory_layer=memory),
        "reflection": MockReflectionLayer(),
        "governance": MockGovernanceLayer(),
        "context": MockContextLayer(),
        "llm": LLMService(),
    }
    # UI state
    st.session_state.chat_history = []  # list of (role, message)
    st.session_state.memories = []      # list of memory dicts for display
    st.session_state.last_retrieval = None
    st.session_state.last_reflection = {"signals": []}
    st.session_state.last_governance = None

services = st.session_state.services

st.set_page_config(page_title="Memory System Dashboard", layout="wide")
st.title("🧠 Memory System Presentation Layer")

# Sidebar for controls
with st.sidebar:
    st.header("Controls")
    user_id = st.text_input("User ID", value="demo_user")
    if st.button("Clear All State"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# Main tabs
tab_chat, tab_memory, tab_retrieval, tab_reflection, tab_governance = st.tabs(
    ["Chat", "Memory", "Retrieval", "Reflection", "Governance"]
)

# ----------------- Chat Tab -----------------
with tab_chat:
    st.subheader("Chat Interface")
    # Display chat history
    for role, msg in st.session_state.chat_history:
        with st.chat_message(role):
            st.markdown(msg)
    # Chat input
    if prompt := st.chat_input("Type your message..."):
        # Add user message
        st.session_state.chat_history.append(("user", prompt))
        with st.chat_message("user"):
            st.markdown(prompt)
        # Simulate processing: store as memory, retrieve, generate response
        # Store user message as a memory (optional)
        mem_id = services["memory"].addMemory(
            userId=user_id,
            content=prompt,
            memory_type="user_input",
            provenance="chat",
            importance=0.5,
            confidence=0.8,
        )
        # Retrieve relevant memories
        retrieved, meta = services["retrieval"].retrieve(
            userId=user_id, queryText=prompt, limit=5
        )
        st.session_state.last_retrieval = {"retrieved": retrieved, "meta": meta}
        # Compose context
        context = services["context"].composeContext(
            userId=user_id,
            retrievedMemories=retrieved,
            maxTokens=200,
            formatHint="bullet",
        )
        # Generate LLM response
        llm_prompt = f"Context:\n{context}\n\nUser: {prompt}\n\nAssistant:"
        response = services["llm"].generate(llm_prompt, max_tokens=150)
        # Store assistant response as memory
        services["memory"].addMemory(
            userId=user_id,
            content=response,
            memory_type="assistant_response",
            provenance="chat",
            importance=0.5,
            confidence=0.8,
        )
        # Reflection: generate signals based on retrieved memories (if any)
        if retrieved:
            mem_ids = [m.get("id") if isinstance(m, dict) else getattr(m, "id", None) for m in retrieved]
            signals = services["reflection"].analyzeFeedback(
                userId=user_id,
                feedbackId=f"fb_{len(st.session_state.chat_history)}",
                relatedMemories=mem_ids,
                llmOutput=response,
            )
            st.session_state.last_reflection["signals"].extend(signals)
        # Governance: validate the assistant response memory (example)
        # We'll just log an audit entry for the turn
        log_id = services["governance"].auditLog(
            userId=user_id,
            operation="CHAT_TURN",
            memoryId=mem_id or "none",
            details={"prompt": prompt, "response": response},
            outcome="PROCESSED",
        )
        st.session_state.last_governance = {"log_id": log_id}
        # Add assistant message to chat
        st.session_state.chat_history.append(("assistant", response))
        with st.chat_message("assistant"):
            st.markdown(response)
        # Refresh to show new messages
        st.rerun()

# ----------------- Memory Tab -----------------
with tab_memory:
    st.subheader("Memory Store")
    if st.button("Refresh Memory List"):
        # Pull all memories for the user
        raw = services["memory"].getAllMemoriesForUser(user_id)
        # Convert to display-friendly dicts
        mem_list = []
        for m in raw:
            if isinstance(m, dict):
                mem_list.append(m)
            else:
                # object with attributes
                mem_list.append(
                    {
                        "id": getattr(m, "id", None),
                        "type": getattr(m, "type", ""),
                        "content": getattr(m, "content", ""),
                        "importance": getattr(m, "importance", 0.0),
                        "confidence": getattr(m, "confidence", 0.0),
                        "source": getattr(m, "source", ""),
                    }
                )
        st.session_state.memories = mem_list
    if st.session_state.memories:
        st.dataframe(
            st.session_state.memories,
            use_container_width=True,
            hide_index=True,
            column_order=("id", "type", "content", "importance", "confidence", "source"),
        )
    else:
        st.info("Click 'Refresh Memory List' to load memories for user.")

# ----------------- Retrieval Tab -----------------
with tab_retrieval:
    st.subheader("Retrieval Activity")
    with st.form("retrieval_form"):
        query = st.text_input("Query Text", value="memory system")
        limit = st.slider("Limit", 1, 20, 5)
        submitted = st.form_submit_button("Retrieve")
    if submitted:
        retrieved, meta = services["retrieval"].retrieve(
            userId=user_id, queryText=query, limit=limit
        )
        st.session_state.last_retrieval = {"retrieved": retrieved, "meta": meta}
    if st.session_state.last_retrieval:
        data = st.session_state.last_retrieval
        retrieved = data["retrieved"]
        meta = data["meta"]
        st.caption(f"Latency: {meta.get('latencyMs', 'N/A')} ms | Sources: {meta.get('sourcesUsed', [])}")
        if retrieved:
            # Convert to table
            rows = []
            for m in retrieved:
                if isinstance(m, dict):
                    rows.append(
                        {
                            "id": m.get("id", ""),
                            "type": m.get("type", ""),
                            "content": m.get("content", ""),
                            "importance": m.get("importance", 0.0),
                            "confidence": m.get("confidence", 0.0),
                            "source": m.get("source", ""),
                        }
                    )
                else:
                    rows.append(
                        {
                            "id": getattr(m, "id", ""),
                            "type": getattr(m, "type", ""),
                            "content": getattr(m, "content", ""),
                            "importance": getattr(m, "importance", 0.0),
                            "confidence": getattr(m, "confidence", 0.0),
                            "source": getattr(m, "source", ""),
                        }
                    )
            st.dataframe(rows, use_container_width=True, hide_index=True)
        else:
            st.warning("No memories matched the query.")

# ----------------- Reflection Tab -----------------
with tab_reflection:
    st.subheader("Reflection Signals")
    if st.button("Generate Reflection Signal (Demo)"):
        # Use last retrieved memories if available, else dummy
        if st.session_state.last_retrieval and st.session_state.last_retrieval["retrieved"]:
            retrieved = st.session_state.last_retrieval["retrieved"]
            mem_ids = [
                m.get("id") if isinstance(m, dict) else getattr(m, "id", None)
                for m in retrieved
            ]
            signals = services["reflection"].analyzeFeedback(
                userId=user_id,
                feedbackId=f"fb_demo_{len(st.session_state.chat_history)}",
                relatedMemories=mem_ids,
                llmOutput="demo reflection trigger",
            )
            st.session_state.last_reflection["signals"].extend(signals)
        else:
            # fallback dummy
            signals = services["reflection"].analyzeFeedback(
                userId=user_id,
                feedbackId="fb_dummy",
                relatedMemories=["dummy_id"],
                llmOutput="dummy",
            )
            st.session_state.last_reflection["signals"].extend(signals)
    if st.session_state.last_reflection["signals"]:
        signals = st.session_state.last_reflection["signals"]
        st.dataframe(
            signals,
            use_container_width=True,
            hide_index=True,
            column_order=("memoryId", "importanceDelta", "confidenceDelta", "correction", "reason"),
        )
    else:
        st.info("No reflection signals generated.")

# ----------------- Governance Tab -----------------
with tab_governance:
    st.subheader("Governance Checks")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Validate Sample Memory"):
            # Create a dummy memory dict for validation
            sample_mem = {
                "id": "sample_001",
                "userId": user_id,
                "type": "test",
                "content": "This is a test memory.",
                "importance": 0.7,
                "confidence": 0.8,
                "source": "validation_test",
            }
            is_valid, reason, sanitized = services["governance"].validateMemory(
                sample_mem, userId=user_id, operation="STORE"
            )
            st.session_state.last_governance = {
                "validation": {"is_valid": is_valid, "reason": reason, "sanitized": sanitized}
            }
    with col2:
        if st.button("Apply Policy (DECAY)"):
            result = services["governance"].applyPolicy(
                policyType="DECAY", context={"importance": 0.4}
            )
            st.session_state.last_governance = {"policy_result": result}
    if st.button("Show Audit Log"):
        # Just show that audit log exists; we don't expose internal list but we can show last log id
        pass
    if st.session_state.last_governance:
        gov = st.session_state.last_governance
        if "validation" in gov:
            v = gov["validation"]
            is_valid = v["is_valid"]
            reason = v["reason"]
            if is_valid:
                st.info("**Memory Validation Status**\n\n- Status: ✓ Approved\n- Reason: {}\n- Recommended Action: Eligible for long-term storage".format(reason))
            else:
                st.warning("**Memory Validation Status**\n\n- Status: ✗ Rejected\n- Reason: {}\n- Recommended Action: Review and sanitize before storage".format(reason))
        if "policy_result" in gov:
            r = gov["policy_result"]
            policy_type = r.get("policyType", "Decay")
            status = r.get("status", "Applied Successfully")
            impact = r.get("impact", "Memory importance reduced based on retention rules")
            lifecycle = r.get("lifecycleState", "Active")
            st.info(f"**Policy Enforcement Result**\n\n- Policy: {policy_type}\n- Status: {status}\n- Impact: {impact}\n- Lifecycle State: {lifecycle}")
        if "log_id" in gov:
            st.write(f"Audit Log ID: {gov['log_id']}")
