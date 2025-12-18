from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

def create_sample_pdf(filename):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Title
    story.append(Paragraph("Introduction to Machine Learning", styles['Title']))
    story.append(Spacer(1, 12))

    # Introduction
    story.append(Paragraph("1. What is Machine Learning?", styles['Heading2']))
    text = """
    Machine Learning (ML) is a subset of artificial intelligence (AI) that focuses on building systems that learn from data. 
    Instead of explicitly programming rules, we feed data into algorithms to train models. These models can then make predictions 
    or decisions without being explicitly programmed to perform the task.
    """
    story.append(Paragraph(text, styles['Normal']))
    story.append(Spacer(1, 12))

    # Types of ML
    story.append(Paragraph("2. Types of Machine Learning", styles['Heading2']))
    
    story.append(Paragraph("2.1 Supervised Learning", styles['Heading3']))
    text = """
    In supervised learning, the model learns from labeled training data. Each example in the training set consists of an input object 
    (typically a vector) and a desired output value (also called the supervisory signal). 
    Examples: Spam classification, House price prediction.
    """
    story.append(Paragraph(text, styles['Normal']))
    story.append(Spacer(1, 12))

    story.append(Paragraph("2.2 Unsupervised Learning", styles['Heading3']))
    text = """
    Unsupervised learning involves training models on data that has not been labeled, classified, or categorized. 
    The goal is to explore the data and find structure within it.
    Examples: Customer segmentation, Anomaly detection.
    """
    story.append(Paragraph(text, styles['Normal']))
    story.append(Spacer(1, 12))

    story.append(Paragraph("2.3 Reinforcement Learning", styles['Heading3']))
    text = """
    Reinforcement learning is an area of ML concerned with how intelligent agents ought to take actions in an environment 
    in order to maximize the notion of cumulative reward.
    Examples: Game playing (Chess, Go), Robot navigation.
    """
    story.append(Paragraph(text, styles['Normal']))
    story.append(Spacer(1, 12))

    # Key Concepts
    story.append(Paragraph("3. Key Concepts", styles['Heading2']))
    text = """
    - **Overfitting**: When a model learns the detail and noise in the training data to the extent that it negatively impacts the performance of the model on new data.
    - **Underfitting**: When a model cannot capture the underlying trend of the data.
    - **Bias-Variance Tradeoff**: The conflict in trying to simultaneously minimize these two sources of error that prevent supervised learning algorithms from generalizing beyond their training set.
    """
    story.append(Paragraph(text, styles['Normal']))

    doc.build(story)
    print(f"PDF created: {filename}")

if __name__ == "__main__":
    create_sample_pdf("sample_lecture.pdf")
