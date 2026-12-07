import os
import logging

from groq import Groq

from dotenv import load_dotenv

from api.services.analytics_service import (
    AnalyticsService
)

load_dotenv()

logger = logging.getLogger(__name__)


class AnalyticsAIService:

    def __init__(self):

        self.analytics_service = (
            AnalyticsService()
        )

        self.client = Groq(

            api_key=os.getenv(
                "GROQ_API_KEY"
            )
        )

    def generate_summary(self, user_id=None):

        summary = (

            self.analytics_service
            .get_summary(user_id=user_id)
        )

        operational = (

            self.analytics_service
            .get_operational_kpis(user_id=user_id)
        )

        cluster_distribution = (

            self.analytics_service
            .get_cluster_distribution(user_id=user_id)
        )

        prompt = f"""
You are a hospitality business analyst.

Generate a concise executive summary
(120-150 words).

Analytics:

Total Predictions:
{summary["total_predictions"]}

Top Cluster:
{summary["top_cluster"]}

Guest Categories:
{summary["total_clusters"]}


Operational Demand:

Dining:
{operational["dining_demand"]}%

Wellness:
{operational["wellness_demand"]}%

Family:
{operational["family_demand"]}%

Business:
{operational["business_demand"]}%

Cluster Distribution:

{cluster_distribution}

Write an executive summary for hotel management.

Do NOT use bullet points.

Use professional language.
"""

        try:
            response = self.client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.4,
                reasoning_effort="low",
                max_completion_tokens=1200
            )

            content = response.choices[0].message.content
            if not content or not content.strip():
                finish_reason = response.choices[0].finish_reason
                logger.error(
                    "Groq returned an empty analytics summary (finish_reason=%s)",
                    finish_reason
                )
                raise RuntimeError("Groq returned an empty analytics summary")

            return {"summary": content.strip()}

        except Exception:
            logger.exception("Failed to generate analytics summary with Groq")
            raise
