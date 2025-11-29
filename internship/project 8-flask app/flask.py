from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1> i am home page</h1>
    <h2> i am running in flask </h2>
    """
@app.route("/about")
def abouta():
    return """
    <h1> i am about page</h1>
    <h2> i am running in flask </h2>
    """
@app.route("/resume")
def above():
    return """
    <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Resume</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
            background: #f5f5f5;
        }

        .container {
            max-width: 900px;
            margin: 40px auto;
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }

        h1, h2 {
            color: #333;
            margin-bottom: 10px;
        }

        .header {
            text-align: center;
            margin-bottom: 30px;
        }

        .header h1 {
            margin: 0;
            font-size: 36px;
            font-weight: bold;
        }

        .header p {
            margin: 5px 0;
            color: #666;
            font-size: 16px;
        }

        .section {
            margin-bottom: 25px;
        }

        .section h2 {
            font-size: 22px;
            border-bottom: 2px solid #0078ff;
            padding-bottom: 5px;
            margin-bottom: 15px;
        }

        ul {
            list-style: square;
            padding-left: 20px;
        }

        .skills span {
            display: inline-block;
            margin: 5px;
            padding: 8px 12px;
            background: #0078ff;
            color: white;
            border-radius: 5px;
            font-size: 14px;
        }

        .flex {
            display: flex;
            justify-content: space-between;
        }

        .item-title {
            font-weight: bold;
            font-size: 18px;
        }

        .item-sub {
            font-size: 14px;
            color: #666;
        }
    </style>
</head>

<body>

<div class="container">

    <!-- Header -->
    <div class="header">
        <h1>Your Name</h1>
        <p>Email: yourmail@gmail.com | Phone: +91 XXXXX XXXXX</p>
        <p>LinkedIn: linkedin.com/in/username | GitHub: github.com/username</p>
    </div>

    <!-- Summary -->
    <div class="section">
        <h2>Profile Summary</h2>
        <p>
            Motivated B.Tech student with strong skills in programming, web development, and problem-solving.
            Passionate about learning new technologies and building real-world projects.
        </p>
    </div>

    <!-- Education -->
    <div class="section">
        <h2>Education</h2>

        <div>
            <div class="flex">
                <span class="item-title">B.Tech in Computer Science</span>
                <span class="item-sub">2023 – Present</span>
            </div>
            <p class="item-sub">Your College Name, City</p>
        </div>

        <div style="margin-top: 15px;">
            <div class="flex">
                <span class="item-title">Class XII (PCM)</span>
                <span class="item-sub">2022</span>
            </div>
            <p class="item-sub">School Name, City</p>
        </div>
    </div>

    <!-- Skills -->
    <div class="section">
        <h2>Skills</h2>
        <div class="skills">
            <span>Python</span>
            <span>Java</span>
            <span>HTML</span>
            <span>CSS</span>
            <span>Flask</span>
            <span>C Programming</span>
            <span>SQL</span>
        </div>
    </div>

    <!-- Projects -->
    <div class="section">
        <h2>Projects</h2>

        <h3 class="item-title">QuickCurrent – Electrical & Plumbing Service App</h3>
        <p class="item-sub">A multi-feature mobile app providing online service booking and tool shopping options. Includes categories, sub-categories, and bilingual support (Hindi & English).</p>

        <h3 class="item-title">Word Counter (C Language)</h3>
        <p class="item-sub">Counts words, characters, and lines from any text input. Designed for Linux terminal usage.</p>

        <h3 class="item-title">Birthday Wish Website</h3>
        <p class="item-sub">A beautiful custom-coded webpage designed to surprise someone special.</p>

    </div>

    <!-- Certificates -->
    <div class="section">
        <h2>Certificates</h2>
        <ul>
            <li>Python Programming – Apna College Alpha Batch</li>
            <li>Linux Administration Basics</li>
            <li>DSA Essentials</li>
        </ul>
    </div>

    <!-- Contact -->
    <div class="section">
        <h2>Personal Details</h2>
        <ul>
            <li>Date of Birth: DD/MM/YYYY</li>
            <li>Address: Your Address Here</li>
            <li>Languages: Hindi, English</li>
        </ul>
    </div>

</div>

</body>
</html>
"""
if __name__ =='__main__':
    app.run(debug = True)