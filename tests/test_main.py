"""Tests for MIMO Workflow Studio"""
import pytest
from src.main import MiMoAgent, AgentConfig, WorkflowEngine

def test_config():
    c = AgentConfig(name="test")
    assert c.name == "test"
    assert c.model == "mimo-v2.5-pro"

def test_workflow():
    e = WorkflowEngine()
    e.add_step("a", None, "test")
    assert len(e.steps) == 1

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
