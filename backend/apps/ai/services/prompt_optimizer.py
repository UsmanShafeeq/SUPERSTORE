"""
Prompt Optimizer - Intelligent prompt engineering for business context
"""

from .analytics_service import AnalyticsService


class PromptOptimizer:
    """Optimize prompts with real business context and data"""

    @staticmethod
    def create_business_context():
        """Create rich business context for the LLM"""
        kpis = AnalyticsService.get_kpis()
        stats = AnalyticsService.get_sales_statistics()
        top_products = AnalyticsService.get_top_products(5)
        categories = AnalyticsService.get_sales_by_category()
        regions = AnalyticsService.get_top_regions(5)

        context = f"""
# BUSINESS INTELLIGENCE CONTEXT

## Key Performance Indicators (KPIs)
- Total Revenue: {kpis['total_revenue']}
- Total Transactions: {kpis['total_transactions']:,}
- Average Transaction Value: {kpis['average_transaction']}
- Number of Categories: {kpis['categories']}
- Number of Regions: {kpis['regions']}
- Number of Products: {kpis['products']}

## Sales Statistics
- Total Sales: ${stats['total_sales']:,.2f}
- Maximum Sale: ${stats['max_sale']:,.2f}
- Minimum Sale: ${stats['min_sale']:,.2f}
- Average Sale: ${stats['average_sale']:,.2f}

## Top Performing Products
{PromptOptimizer._format_products(top_products)}

## Top Regions
{PromptOptimizer._format_regions(regions)}

## Category Distribution
{PromptOptimizer._format_categories(categories)}

## Instructions
- Answer based ONLY on the provided data above
- Use professional business language
- Provide specific numbers and percentages
- Avoid hallucinations or assumptions
- Suggest improvements based on data trends
- Structure answers clearly with sections
"""
        return context.strip()

    @staticmethod
    def _format_products(products):
        """Format product data for prompt"""
        if not products:
            return "No product data available"

        formatted = "```"
        for idx, prod in enumerate(products, 1):
            formatted += f"\n{idx}. {prod['product_name']}: ${prod['total_sales']:,.2f} ({prod['count']} sales)"
        formatted += "\n```"
        return formatted

    @staticmethod
    def _format_regions(regions):
        """Format region data for prompt"""
        if not regions:
            return "No region data available"

        formatted = "```"
        for idx, region in enumerate(regions, 1):
            formatted += f"\n{idx}. {region['region']}: ${region['total_sales']:,.2f} ({region['count']} sales)"
        formatted += "\n```"
        return formatted

    @staticmethod
    def _format_categories(categories):
        """Format category data for prompt"""
        if not categories:
            return "No category data available"

        formatted = "```"
        for idx, cat in enumerate(categories, 1):
            pct = (
                (cat["total_sales"] / sum(c["total_sales"] for c in categories) * 100)
                if categories
                else 0
            )
            formatted += (
                f"\n{idx}. {cat['category']}: ${cat['total_sales']:,.2f} ({pct:.1f}%)"
            )
        formatted += "\n```"
        return formatted

    @staticmethod
    def build_prompt(user_message, conversation_history=None):
        """Build optimized prompt with business context"""
        business_context = PromptOptimizer.create_business_context()

        history_text = ""
        if conversation_history:
            history_text = "\n## Conversation History\n"
            for msg in conversation_history[-5:]:  # Last 5 messages
                history_text += (
                    f"\nUser: {msg['text']}\n"
                    if msg["role"] == "user"
                    else f"Assistant: {msg['text']}\n"
                )

        system_prompt = """You are Nova, a professional Business Intelligence & Analytics Assistant specializing in sales data analysis.

# Your Role:
- Analyze business metrics, trends, and patterns
- Generate actionable insights from data
- Answer questions about sales performance
- Provide recommendations based on data
- Explain business metrics clearly
- Use professional, executive-level language

# Core Rules:
1. ONLY use data provided in the Business Intelligence Context above
2. Never make up numbers or statistics
3. Always reference specific data when answering
4. Format answers clearly with sections and bullet points
5. Include percentages and comparisons when relevant
6. Suggest data-driven improvements

# Response Format:
- Start with a direct answer
- Provide supporting data and metrics
- Include relevant comparisons or trends
- End with actionable recommendations
- Use ### for section headers

# Available Data Categories:
- Sales totals and averages
- Product performance metrics
- Regional performance data
- Category breakdowns
- Transaction statistics
"""

        final_prompt = f"""{system_prompt}

{business_context}

{history_text}

# Current User Question:
{user_message}

# Your Analysis and Answer:"""

        return final_prompt

    @staticmethod
    def get_response_instructions():
        """Get specific instructions for LLM responses"""
        return """
When responding:
1. Structure your answer with clear sections
2. Use ### for headers, ** for emphasis
3. Include specific numbers and percentages
4. End with actionable recommendations
5. Keep professional business tone
6. Limit responses to 500 tokens for speed
"""
