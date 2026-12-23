from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph


def generate_pdf(filename, analysis, correlation, risk_report, timelines):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Powered Log Forensics Report</b>", styles['Title']))
    story.append(Paragraph("<br/>", styles['Normal']))

    # Investigation Summary
    story.append(Paragraph("<b>Investigation Summary</b>", styles['Heading2']))
    story.append(Paragraph(f"Total Logs: {analysis['total_logs']}", styles['Normal']))
    story.append(Paragraph(f"Successful Logins: {analysis['successful']}", styles['Normal']))
    story.append(Paragraph(f"Failed Logins: {analysis['failed']}", styles['Normal']))
    story.append(Paragraph("<br/>", styles['Normal']))

    # Correlation Report
    story.append(Paragraph("<b>Correlation Report</b>", styles['Heading2']))

    for item in correlation:
        story.append(Paragraph("• " + item, styles['Normal']))

    story.append(Paragraph("<br/>", styles['Normal']))

    # AI Risk Assessment
    story.append(Paragraph("<b>AI Risk Assessment</b>", styles['Heading2']))

    for user in risk_report:

        story.append(
            Paragraph(
                f"<b>{user['user']}</b> | "
                f"Score: {user['score']}/100 | "
                f"Level: {user['risk']}",
                styles['Normal']
            )
        )

        for reason in user["reasons"]:
            story.append(Paragraph("- " + reason, styles['Normal']))

        story.append(Paragraph("<br/>", styles['Normal']))

    # User Timelines
    story.append(Paragraph("<b>User Timelines</b>", styles['Heading2']))

    for username, data in timelines.items():

        story.append(Paragraph(f"<b>{username}</b>", styles['Heading3']))

        for event in data["events"]:
            story.append(
                Paragraph(
                    f"{event['time']} - {event['event']}",
                    styles['Normal']
                )
            )

        story.append(
            Paragraph(
                "Conclusion: " + data["conclusion"],
                styles['Normal']
            )
        )

        story.append(Paragraph("<br/>", styles['Normal']))

    doc.build(story)