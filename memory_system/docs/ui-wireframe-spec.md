# UI Wireframe Specification

This document provides a textual wireframe for each screen, describing the layout and placement of UI components. No implementation details, styling, or frontend code are included.

## General Layout Principles
- The application uses a responsive layout with a fixed-width content area (max 1200px) centered on the screen.
- The sidebar navigation is 240px wide and collapsible.
- The main panel occupies the remaining width.
- Auxiliary panels (like Agent Activity) can overlay or sit alongside the main panel when toggled.
- All components follow a consistent spacing (8px grid) and typography scale.

---

## 1. Chat Interface (Default Main Panel)

```
+----------------------------------------------------------------------------------+
| Sidebar (collapsed) |                                                            |
| [Chat] [Agent] [Mem] [Ret] [Ref] [Gov] [Ana] [Hist]                            |  <-- Sidebar icons
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
|                                                                                 |
+----------------------------------------------------------------------------------+
|  MessageList (scrollable)                                                       |
|  |                                                                            |  |
|  | [Avatar] Message bubble (user)                                             |  |
|  | [Avatar] Message bubble (AI)                                               |  |
|  | ...                                                                        |  |
|  |                                                                            |  |
|  +----------------------------------------------------------------------------+  |
|                                                                                 |
|  InputArea                                                                      |
|  | [TextInputField______________________] [SendButton] [Attachment] [Voice]    |  |
|  +----------------------------------------------------------------------------+  |
|                                                                                 |
|  [ContextButton] [SettingsButton]                                               |
+----------------------------------------------------------------------------------+
```

**Notes:**
- Sidebar icons are visible; text labels appear on hover or when sidebar is expanded.
- MessageList shows conversation bubbles with avatars.
- InputArea includes text field, send button, and optional attachment/voice buttons.
- ContextButton (sparkles) opens the Retrieval Context Viewer modal.
- SettingsButton (gear) opens user settings modal (not detailed, out of scope).

---

## 2. Agent Activity Panel (Toggleable Sidebar Pane)

When toggled, appears as a pane on the right side of the main panel (or left if sidebar is on right; we assume left sidebar, so activity pane on right).

```
+----------------------------------------------------------------------------------+
| Sidebar | Main Panel (Chat Interface)   | Activity Pane (toggled)             |
| [Chat]  |                               | +-------------------------------+   |
| [Agent] |                               | | Agent Activity                  |   |
| [Mem]   |                               | |-------------------------------|   |
| [Ret]   |                               | | [ActivityItem]                  |   |
| [Ref]   |                               | | | [Icon] Retrieving... [Success] |   |
| [Gov]   |                               | | | [Icon] Storing memory    [Success] |   |
| [Ana]   |                               | | | [Icon] Reflecting    [Pending] |   |
| [Hist]  |                               | | +-------------------------------+   |
|         |                               | | [ActivityItem]                  |   |
|         |                               | | ...                           |   |
|         |                               | +-------------------------------+   |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
|         |                               |                                 |
+----------------------------------------------------------------------------------+
```

**Notes:**
- Activity Pane shows a scrollable list of activity items.
- Each item has an icon, label, status, timestamp, and expandable details.

---

## 3. Memory Panel (Dedicated Screen - Replaces Main Panel)

```
+----------------------------------------------------------------------------------+
| Sidebar |                                                                        |
| [Chat]  |  Memory Bank                                                       [x] |
| [Agent] |  [Search__________________] [Filter▼] [View: List]                 |
| [Mem]   |  [+ New Memory]                                                                 |
| [Ret]   |                                                                              |
| [Ref]   |                                                                              |
| [Gov]   |  +--------------------------------------------------------------------------+  |
| [Ana]   |  | [MemoryItem]                                                               |  |
| [Hist]  |  | | [TypeBadge] Content...                                                     |  |
|         |  | | Importance: [===-----] Confidence: [====--] Source: convo_001            |  |
|         |  | | [Eye] [Pencil] [Trash]                                                   |  |
|         |  | +--------------------------------------------------------------------------+  |
|         |  | [MemoryItem]                                                               |  |
|         |  | | ...                                                                      |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |                                                                              |  |
|         |  |  [No memories found]                                                             |  |
|         |  |  [Illustration]                                                                    |  |
|         |  |  "No memories found. Start a conversation to create memories."                 |  |
|         |  |  [Start Chatting]                                                              |  |
|         |  +--------------------------------------------------------------------------+  |
|                                                                              |
+----------------------------------------------------------------------------------+
```

**Notes:**
- Header includes search, filter, view toggle, and new memory button.
- MemoryList shows items with type badge, content, importance/confidence meters, source, and action buttons.
- Empty state shown when no memories match.

---

## 4. Retrieval Context Viewer (Modal Centered Over Main Panel)

```
+----------------------------------------------------------------------------------+
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
+----------------------------------------------------------------------------------+
|  [x] Retrieval Context                                               [Copy]      |
|                                                                                  |
|  Query: "draft email manager memory system project"                              |
|  Retrieved 3 memories • 42ms                                                     |
|                                                                                  |
|  +-----------------------------------------------------------------------------+ |
|  | 1. [TypeBadge] User is currently working on a memory system project...     | |
|  |    Importance: 0.70 • Recency: 0.90 • Access: 1.00 • Score: 0.63          | |
|  |    Source: convo_001                                                       | |
|  +-----------------------------------------------------------------------------+ |
|  | 2. [TypeBadge] User's long-term goal is to become a senior software...    | |
|  |    Importance: 0.90 • Recency: 0.60 • Access: 0.00 • Score: 0.54          | |
|  |    Source: convo_001                                                       | |
|  +-----------------------------------------------------------------------------+ |
|  | 3. [TypeBadge] User prefers to communicate in a formal tone.               | |
|  |    Importance: 0.80 • Recency: 0.70 • Access: 0.00 • Score: 0.56          | |
|  |    Source: convo_001                                                       | |
|  +-----------------------------------------------------------------------------+ |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
|                                                                                  |
+----------------------------------------------------------------------------------+
```

**Notes:**
- Modal is centered, with close button (x) and copy button.
- Shows query, latency, and count.
- List of retrieved memories ranked by score, with breakdown of importance, recency, access.
- Each item shows type badge, content, score breakdown, and source.

---

## 5. Reflection Panel (Dedicated Screen)

```
+----------------------------------------------------------------------------------+
| Sidebar |                                                                        |
| [Chat]  |  Reflection & Learning                                             [x] |
| [Agent] |  [Refresh]                                                                     |
| [Mem]   |                                                                              |
| [Ret]   |  Feedback Summary                                                            |
| [Ref]   |  Total Feedback: 12                                                  |
| [Gov]   |  Positive Ratio: 85%                                                   |
| [Ana]   |  Recent Updates: 3 memories updated in last hour                     |
| [Hist]  |                                                                              |
|         |  Learning Signals                                                    |
|         |  +--------------------------------------------------------------------------+  |
|         |  | [SignalItem]                                                               |  |
|         |  | | [Icon] Importance Boost                                                   |  |
|         |  | | Updated memory: "User prefers formal tone" → importance 0.8 → 0.9    |  |
|         |  | | Related: [mem_abc123]                                                    |  |
|         |  | | Time: 2 min ago                                                          |  |
|         |  | +--------------------------------------------------------------------------+  |
|         |  | [SignalItem]                                                               |  |
|         |  | | [Icon] Correction                                                         |  |
|         |  | | Added: "User now prefers casual tone in team chats"                      |  |
|         |  | | Related: [mem_def456]                                                    |  |
|         |  | | Time: 10 min ago                                                         |  |
|         |  | +--------------------------------------------------------------------------+  |
|         |  | ...                                                                        |  |
|         |  +--------------------------------------------------------------------------+  |
|         |                                                                              |
|         |  Model Improvement                                                           |
|         |  Last updated: Today 10:00 AM                                              |
|         |  Classification model retrained with new feedback                            |
|         |  [View Details]                                                              |
|                                                                              |
+----------------------------------------------------------------------------------+
```

**Notes:**
- Header with refresh button.
- Feedback summary shows totals.
- Learning signals list shows each signal with icon, description, related memory link, and timestamp.
- Model improvement section shows last update and description.

---

## 6. Governance Status Panel (Dedicated Screen)

```
+----------------------------------------------------------------------------------+
| Sidebar |                                                                        |
| [Chat]  |  Governance & Safety                                               [x] |
| [Agent] |  [Refresh]                                                                     |
| [Mem]   |                                                                              |
| [Ret]   |  Policy Status                                                               |
| [Ref]   |  +--------------------------------------------------------------------------+  |
|         |  | Data Minimization    [●] Active   Last checked: 2 min ago [Details] |  |
|         |  | Consent Check        [●] Active   Last checked: 1 min ago [Details] |  |
|         |  | Access Control       [●] Active   Last checked: 30 sec ago [Details]|  |
|         |  | ...                                                                        |  |
|         |  +--------------------------------------------------------------------------+  |
|         |                                                                              |
|         |  Audit Log                                                                   |
|         |  [Search__________________] [Date▼] [Level▼]                                 |
|         |  +--------------------------------------------------------------------------+  |
|         |  | [LogItem]                                                                  |  |
|         |  | | 10:05:23 [Info] STORE    user_abc [mem_123] SUCCESS                |  |
|         |  | |   Details: {importance:0.8, type:"user_preference"}                  |  |
|         |  +--------------------------------------------------------------------------+  |
|         |  | [LogItem]                                                                  |  |
|         |  | | 10:04:10 [Warn]  DELETE    user_def [mem_456] FAILURE              |  |
|         |  | |   Details: Unauthorized                                                |  |
|         |  +--------------------------------------------------------------------------+  |
|         |  | ...                                                                        |  |
|         |  +--------------------------------------------------------------------------+  |
|         |                                                                              |
|         |  Data Subject Rights                                                         |
|         |  [Export Data] [Delete All Data] [Manage Consent]                            |
|                                                                              |
+----------------------------------------------------------------------------------+
```

**Notes:**
- Header with refresh.
- Policy status grid shows each policy with indicator and last checked.
- Audit log viewer includes search, filters, and scrollable log entries with expandable details.
- Data subject rights buttons at bottom.

---

## 7. Analytics Dashboard (Dedicated Screen)

```
+----------------------------------------------------------------------------------+
| Sidebar |                                                                        |
| [Chat]  |  System Analytics                                              [x] |
| [Agent] |  [Last hour] [Today] [Week] [Refresh]                                |
| [Mem]   |                                                                              |
| [Ret]   |                                                                              |
| [Ref]   |  +------------------+------------------+------------------+            |
|         |  | Avg Latency      | Store Ops/sec    | Memory Count     |            |
|         |  | 42 ms            | 15.2 /sec        | 1,240            |            |
|         |  | ●●●●●○○○○○ <100ms | ●●●●●●○○○○ | ●●●●●●●○○○ |            |
|         |  +------------------+------------------+------------------+            |
|         |  | Active Users     | Feedback Rate    | Cache Hit Ratio  |            |
|         |  | 87               | 12% /hr          | 78%              |            |
|         |  | ●●●●●●●○○○○ | ●●●○○○○○○○○ | ●●●●●●○○○○ |            |
|         |  +------------------+------------------+------------------+            |
|         |                                                                              |
|         |  [Chart Tabs: Retrieval Performance | Memory Growth | Feedback Trends]    |
|         |                                                                              |
|         |  +--------------------------------------------------------------------------+  |
|         |  | [Line chart showing latency over time]                                   |  |
|         |  +--------------------------------------------------------------------------+  |
|         |                                                                              |
|         |  Key Insights                                                                |
|         |  • Retrieval latency improved 10% after cache warmup                        |
|         |  • Memory growth rate stable at 5%/day                                       |
|         |  • Feedback ratio increasing with user engagement                            |
|                                                                              |
+----------------------------------------------------------------------------------+
```

**Notes:**
- Header with time range selector and refresh.
- Metrics grid shows tiles with label, value, trend indicator (bars), and target if applicable.
- Chart tabs switch between different visualizations.
- Insights box shows bullet points.

---

## 8. Conversation History (Dedicated Screen)

```
+----------------------------------------------------------------------------------+
| Sidebar |                                                                        |
| [Chat]  |  Conversation History                                            [x] |
| [Agent] |  [Search__________________] [Filter▼] [New Conversation]             |
| [Mem]   |                                                                              |
| [Ret]   |                                                                              |
| [Ref]   |                                                                              |
| [Gov]   |                                                                              |
| [Ana]   |                                                                              |
| [Hist]  |                                                                              |
|         |  +--------------------------------------------------------------------------+  |
|         |  | [ConversationItem]                                                         |  |
|         |  | | Title: "Memory System Design Discussion"                                 |  |
|         |  | | Preview: "We discussed the architecture of the memory system..."       |  |
|         |  | | Jun 20, 14:30 - 15:45                                                    |  |
|         |  | | 12 messages                                                                |  |
|         |  | | [Star] [Archive] [⋮]                                                       |  |
|         |  | +--------------------------------------------------------------------------+  |
|         |  | [ConversationItem]                                                         |  |
|         |  | | Title: "Project Planning"                                                |  |
|         |  | | Preview: "Outlined Q3 goals and resource allocation..."                |  |
|         |  | | Jun 19, 09:00 - 10:15                                                    |  |
|         |  | | 8 messages                                                                 |  |
|         |  | | [Star] [Archive] [⋮]                                                       |  |
|         |  | +--------------------------------------------------------------------------+  |
|         |  | ...                                                                        |  |
|         |  +--------------------------------------------------------------------------+  |
|         |                                                                              |
|         |  [No conversation history yet]                                               |  |
|         |  |  [Illustration]                                                              |  |
|         |  |  "No conversation history yet."                                             |  |
|         |  |  [Start Chatting]                                                            |  |
|                                                                              |
+----------------------------------------------------------------------------------+
```

**Notes:**
- Header with search, filter, and new conversation button.
- Conversation list shows items with title, preview, timestamp range, message count, and action buttons (star, archive, menu).
- Empty state shown when no conversations.

-- End of Wireframe Specification --