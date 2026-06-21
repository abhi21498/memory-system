# UI Component Tree

This document breaks down each screen into its constituent UI components, organized hierarchically. No implementation details or frontend code are included.

## 1. Chat Interface (Main Panel)
- ChatContainer
  - MessageList (scrollable)
    - MessageItem (repeats for each message)
      - Avatar (user or AI)
      - MessageBubble
        - TextContent
        - Timestamp
        - Actions (copy, react) [optional]
  - InputArea
    - TextInputField (with placeholder: "Ask anything...")
    - SendButton (icon: paper plane)
    - AttachmentButton (icon: paperclip) [optional, for future]
    - VoiceInputButton (icon: mic) [optional, for future]
  - ContextButton (icon: sparkles) [opens Retrieval Context Viewer]
  - SettingsButton (icon: gear) [opens user settings modal]

## 2. Agent Activity Panel (Toggleable Sidebar or Dedicated Screen)
- ActivityPanelHeader
  - Title: "Agent Activity"
  - ToggleButton (pin/unpin to sidebar)
  - CloseButton (if in dedicated screen)
- ActivityFeed (scrollable)
  - ActivityItem (repeats for each activity)
    - ActivityIcon (tool type: e.g., retrieval, reflection, storage)
    - ActivityLabel (e.g., "Retrieving memories", "Updating importance")
    - ActivityStatus (pending, success, error)
    - ActivityTimestamp
    - ActivityDetails (expandable section: shows inputs/outputs, metrics)

## 3. Memory Panel (Dedicated Screen)
- MemoryPanelHeader
  - Title: "Memory Bank"
  - NewMemoryButton (icon: plus) [opens Add Memory modal]
  - SearchBar (placeholder: "Search memories...")
  - FilterDropdown (by type, date range, importance)
  - ViewToggle (list view / grid view)
- MemoryList (scrollable)
  - MemoryItem (repeats for each memory)
    - MemoryTypeBadge (color-coded by type)
    - MemoryContent (truncated, with tooltip on hover)
    - MetadataRow
      - ImportanceMeter (visual bar 0-1)
      - ConfidenceMeter (visual bar 0-1)
      - SourceText (e.g., "convo_001")
      - Timestamp
    - ActionButtons
      - EyeIcon (view full memory)
      - PencilIcon (edit memory)
      - TrashIcon (delete memory) [requires confirmation]
- EmptyState (when no matches)
  - Illustration
  - Text: "No memories found. Start a conversation to create memories."
  - PrimaryButton: "Start Chatting"

## 4. Retrieval Context Viewer (Modal or Dedicated Screen)
- ContextViewerHeader
  - Title: "Retrieval Context"
  - CloseButton (x)
  - CopyButton (icon: copy) [copies formatted context]
- QueryDisplay
  - QueryText (the last user query)
  - QueryTimestamp
- RetrievalStats
  - LatencyBadge (e.g., "45ms")
  - MemoriesReturned (count)
  - SourcesUsed (icons: vector, keyword, graph)
- ContextList (scrollable)
  - ContextItem (repeats for each retrieved memory)
    - RankBadge (e.g., "1.", "2.")
    - MemoryTypeIcon
    - MemoryContent (highlighted query terms)
    - ScoreBreakdown
      - ImportanceScore
      - RecencyScore
      - AccessScore
      - FinalScore (weighted)
    - SourceInfo (provenance)
- NoResultsState
  - Illustration
  - Text: "No memories were retrieved for this query."
  - Suggestion: "Try rephrasing or check your memories in the Memory Panel."

## 5. Reflection Panel (Dedicated Screen)
- ReflectionPanelHeader
  - Title: "Reflection & Learning"
  - RefreshButton (icon: circular arrow)
- FeedbackSummary
  - TotalFeedbackReceived (count)
  - PositiveFeedbackRatio (percentage)
  - RecentUpdatesSummary (text: "3 memories updated in last hour")
- LearningSignalsList (scrollable)
  - SignalItem (repeats for each reflection signal)
    - SignalTypeIcon (e.g., importance boost, correction, decay)
    - SignalDescription
    - RelatedMemoryLink (navigates to memory in Memory Panel)
    - SignalTimestamp
    - ConfidenceIndicator (if applicable)
- ModelUpdatesSection
  - Title: "Model Improvement"
  - LastUpdateTimestamp
  - UpdateDescription (e.g., "Classification model retrained with new feedback")
  - ViewDetailsButton (opens modal with metrics)

## 6. Governance Status Panel (Dedicated Screen)
- GovernancePanelHeader
  - Title: "Governance & Safety"
  - RefreshButton
- PolicyStatusGrid
  - PolicyItem (repeats for each policy: e.g., Data Minimization, Consent Check)
    - PolicyName
    - StatusIndicator (green/yellow/red)
    - LastCheckedTimestamp
    - DetailsButton (opens policy log)
- AuditLogViewer
  - AuditLogSearchBar (placeholder: "Search logs...")
  - DateRangeFilter
  - LogLevelFilter (Info, Warning, Error)
  - AuditLogList (scrollable)
    - LogItem (repeats for each log entry)
      - LogTimestamp
      - LogLevelIcon
      - OperationType (e.g., STORE, DELETE, REFLECT_UPDATE)
      - UserID (hashed for privacy)
      - MemoryID (truncated, links to Memory Panel)
      - Outcome (SUCCESS/FAILURE)
      - Details (expandable: shows JSON payload)
- DataSubjectRequestsSection
  - Title: "User Rights"
  - ExportDataButton
  - DeleteAllDataButton (requires confirmation)
  - ConsentManagementButton

## 7. Analytics Dashboard (Dedicated Screen)
- AnalyticsDashboardHeader
  - Title: "System Analytics"
  - TimeRangeSelector (e.g., Last hour, Today, Week)
  - RefreshButton
- MetricsGrid (responsive tiles)
  - MetricTile (repeats for each metric)
    - MetricLabel (e.g., "Avg Retrieval Latency")
    - MetricValue (with unit: "42 ms")
    - MetricTrend (small sparkline or arrow)
    - MetricTarget (if applicable: e.g., "<100ms")
  - Specific tiles:
    - Retrieval Latency (p95)
    - Store Operations/sec
    - Memory Count (total)
    - Active Users (today)
    - Feedback Rate
    - Cache Hit Ratio
- ChartsSection
  - ChartTabs (Retrieval Performance, Memory Growth, Feedback Trends)
    - Each tab shows a relevant chart (line, bar, pie) with axis labels and legend.
- InsightsBox
  - Title: "Key Insights"
  - InsightList (bullet points: e.g., "Retrieval latency improved 10% after cache warmup")

## 8. Conversation History (Dedicated Screen)
- ConversationHistoryHeader
  - Title: "Conversation History"
  - SearchBar (placeholder: "Search conversations...")
  - FilterDropdown (by date, tags, participants)
  - NewConversationButton (icon: plus)
- ConversationList (scrollable)
  - ConversationItem (repeats for each conversation)
    - ConversationTitle (auto-generated or user-set)
    - PreviewText (first few lines)
    - TimestampRange (start - end)
    - MessageCountBadge
    - ReactionButtons (star, archive) [optional]
    - MenuButton (three dots) [options: Rename, Delete, Export]
- EmptyState
  - Illustration
  - Text: "No conversation history yet."
  - PrimaryButton: "Start Chatting"

-- End of Component Tree --