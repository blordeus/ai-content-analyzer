from dotenv import load_dotenv
import anthropic
import csv
import os

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def load_titles_from_csv(filepath, title_column="title"):
    titles = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get(title_column):
                titles.append(row[title_column])
    return titles


def analyze_content_gap(client_titles, competitor_titles, client_name="Our Client", competitor_name="Competitor"):
    prompt = f"""
You are a senior content strategist analyzing two brands' blog content.

{client_name} publishes content on these topics:
{chr(10).join(f"- {t}" for t in client_titles)}

{competitor_name} publishes content on these topics:
{chr(10).join(f"- {t}" for t in competitor_titles)}

Provide a structured content gap analysis with these exact sections:

1. TOPICS COMPETITOR COVERS THAT CLIENT DOESN'T
List specific topic areas the competitor addresses that the client is missing.

2. CONTENT OPPORTUNITIES
List 5 specific blog post titles the client should write based on the gaps.

3. POSITIONING DIFFERENCES
One paragraph on how the two brands position themselves differently based on their content.

4. QUICK WINS
List 3 immediate actions the client can take to close the content gap.

Be specific and actionable. Write for a marketing manager audience.
"""

    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return message.content[0].text


def save_report(analysis, filename="content_gap_report.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(analysis)
    print(f"Report saved to {filename}")


# --- Run ---
# For now we'll use sample data to test
# Later you'll swap these for real CSVs from your scraper

#client_titles = load_titles_from_csv("client_blog.csv")
#competitor_titles = load_titles_from_csv("competitor_blog.csv")

client_titles = [
    "How to Start a Nonprofit",
    "Fundraising Tips for Small Organizations",
    "Building Your Donor Base",
    "Grant Writing 101",
    "Volunteer Management Basics"
]

competitor_titles = [
    "The Complete Guide to Nonprofit Social Media",
    "Email Marketing for Nonprofits: A 2024 Playbook",
    "How to Run a Successful Giving Tuesday Campaign",
    "Nonprofit SEO: Getting Found by Donors Online",
    "Using Data to Improve Donor Retention",
    "Facebook Ads for Nonprofits: Step by Step",
    "How to Write a Compelling Nonprofit Newsletter",
    "Building a Monthly Giving Program",
    "Nonprofit Video Marketing on a Budget",
    "How to Use Google Ad Grants"
]

print("Analyzing content gap...\n")
analysis = analyze_content_gap(
    client_titles,
    competitor_titles,
    client_name="Small Nonprofit Client",
    competitor_name="Competitor Nonprofit"
)

print(analysis)
save_report(analysis)