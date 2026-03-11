"""
Tests for {topic} sample
"""

import pytest
from src.main import Trend, TrendRepository, TrendService


def test_create_trend():
    repo = TrendRepository()
    service = TrendService(repo)
    trend = service.create_trend("Test", "IA", 0.5)

    assert trend.title == "Test"
    assert trend.category == "IA"
    assert trend.relevance_score == 0.5
    assert trend.id is not None


def test_get_top_trends():
    repo = TrendRepository()
    service = TrendService(repo)
    service.create_trend("A", "IA", 0.9)
    service.create_trend("B", "IA", 0.8)

    top = service.get_top_trends(5)
    assert len(top) == 2
    assert top[0].title == "A"  # highest score first


def test_get_statistics():
    repo = TrendRepository()
    service = TrendService(repo)
    service.create_trend("A", "IA", 0.9)
    service.create_trend("B", "Arquitetura", 0.8)

    stats = service.get_statistics()
    assert stats["total_trends"] == 2
    assert "IA" in stats["categories"]
    assert "Arquitetura" in stats["categories"]
