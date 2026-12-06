
from threading import Lock
from datetime import datetime

from crewai.events import (
    BaseEventListener,
    AgentExecutionStartedEvent,
    AgentExecutionCompletedEvent,
    TaskStartedEvent,
    TaskCompletedEvent,
    ToolUsageStartedEvent,
    ToolUsageFinishedEvent,
)


class ResearchEventListener(BaseEventListener):

    def __init__(self):
        super().__init__()
        self.events = []
        self.lock = Lock()

    def record(self, event_name, details):
        with self.lock:
            self.events.append({
                "timestamp": datetime.now().strftime("%H:%M:%S"),
                "event": event_name,
                "details": details
            })

    def clear(self):
        with self.lock:
            self.events.clear()

    def get_events(self):
        with self.lock:
            return list(self.events)

    def setup_listeners(self, bus):

        @bus.on(AgentExecutionStartedEvent)
        def agent_started(source, event):
            agent = getattr(event, "agent", None)
            role = getattr(agent, "role", "Agent")
            self.record("Agent Started", role)

        @bus.on(AgentExecutionCompletedEvent)
        def agent_completed(source, event):
            agent = getattr(event, "agent", None)
            role = getattr(agent, "role", "Agent")
            self.record("Agent Completed", role)

        @bus.on(TaskStartedEvent)
        def task_started(source, event):
            self.record("Task Started", "A research task has started")

        @bus.on(TaskCompletedEvent)
        def task_completed(source, event):
            self.record("Task Completed", "A research task has finished")

        @bus.on(ToolUsageStartedEvent)
        def tool_started(source, event):
            self.record("Tool Started", "Research tool executing")

        @bus.on(ToolUsageFinishedEvent)
        def tool_finished(source, event):
            self.record("Tool Completed", "Research tool finished")
