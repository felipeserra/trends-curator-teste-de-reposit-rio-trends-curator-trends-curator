"""
Sample code for Teste de Repositório - trends-curator
Author: Felipe Serra
Email: felipeserra@hotmail.com
LinkedIn: https://www.linkedin.com/in/felipe-serra
"""

from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime
import json


@dataclass
class Trend:
    """Represents a technology trend."""
    id: str
    title: str
    category: str
    relevance_score: float
    created_at: datetime

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "category": self.category,
            "relevance_score": self.relevance_score,
            "created_at": self.created_at.isoformat()
        }


class TrendRepository:
    """Repository pattern for trend data."""

    def __init__(self):
        self._trends: List[Trend] = []

    def add(self, trend: Trend) -> Trend:
        self._trends.append(trend)
        return trend

    def get_recent(self, days: int = 10) -> List[Trend]:
        cutoff = datetime.now().timestamp() - (days * 86400)
        return [
            t for t in self._trends
            if t.created_at.timestamp() >= cutoff
        ]

    def get_by_category(self, category: str) -> List[Trend]:
        return [t for t in self._trends if t.category == category]


class TrendService:
    """Business logic for trend management."""

    def __init__(self, repository: TrendRepository):
        self.repository = repository

    def create_trend(self, title: str, category: str, relevance: float) -> Trend:
        trend = Trend(
            id=f"trend-{int(datetime.now().timestamp())}",
            title=title,
            category=category,
            relevance=relevance,
            created_at=datetime.now()
        )
        return self.repository.add(trend)

    def get_top_trends(self, limit: int = 10) -> List[Trend]:
        recent = self.repository.get_recent(10)
        return sorted(recent, key=lambda t: t.relevance_score, reverse=True)[:limit]

    def get_statistics(self) -> dict:
        trends = self.repository.get_recent(10)
        categories = {}
        for t in trends:
            categories[t.category] = categories.get(t.category, 0) + 1
        return {
            "total_trends": len(trends),
            "categories": categories,
            "average_relevance": sum(t.relevance_score for t in trends) / len(trends) if trends else 0
        }


def main():
    """Example usage of the Trend analysis system."""
    print("🚀 trends-curator example: {'name': 'Teste de Repositório - trends-curator', 'category': 'Testing', 'sources': ['https://example.com']}")
    print("Author: Felipe Serra")
    print(f"Date: {datetime.now().date()}\n")

    # Setup
    repo = TrendRepository()
    service = TrendService(repo)

    # Create sample trends
    service.create_trend("Agentes Autônomos", "IA", 0.9)
    service.create_trend("Edge AI", "IA", 0.8)
    service.create_trend("Prompt Engineering", "IA", 0.85)
    service.create_trend("Serverless", "Arquitetura", 0.75)

    # Query
    top_trends = service.get_top_trends(5)

    print("📊 Top trends (last 10 days):")
    for i, trend in enumerate(top_trends, 1):
        print(f"{i}. {trend.title} ({trend.category}) - Score: {trend.relevance_score:.2f}")

    # Statistics
    stats = service.get_statistics()
    print(f"\n📈 Statistics: {json.dumps(stats, indent=2)}")

    print("\n✅ Example completed successfully!")


if __name__ == "__main__":
    main()
