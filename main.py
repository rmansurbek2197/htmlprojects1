my_name = "Ali Valiyev"
my_email = "ali.valiyev@example.com"
my_linkedin_url = "https://linkedin.com/in/alivaliyev"
my_github_url = "https://github.com/alivaliyev"
profile_image_url = "https://via.placeholder.com/150"

html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{my_name}'s Portfolio</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 0; background-color: #e9ecef; color: #343a40; line-height: 1.6; }}
        header {{ background-color: #007bff; color: #ffffff; padding: 1.5em 0; text-align: center; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        header h1 {{ margin: 0; font-size: 2.5em; }}
        nav {{ margin-top: 10px; }}
        nav a {{ color: #ffffff; margin: 0 20px; text-decoration: none; font-weight: bold; transition: color 0.3s ease; }}
        nav a:hover {{ color: #cfe2ff; }}
        .container {{ max-width: 960px; margin: 20px auto; padding: 0 15px; }}
        .section {{ background-color: #ffffff; margin-bottom: 25px; padding: 30px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.05); }}
        .section h2 {{ color: #007bff; border-bottom: 2px solid #007bff; padding-bottom: 10px; margin-bottom: 20px; }}
        .profile-img {{ max-width: 180px; height: 180px; object-fit: cover; border-radius: 50%; display: block; margin: 0 auto 25px auto; border: 4px solid #007bff; box-shadow: 0 0 10px rgba(0,123,255,0.3); }}
        .contact-links a {{ display: block; margin-bottom: 12px; color: #007bff; text-decoration: none; font-weight: 500; font-size: 1.1em; transition: color 0.3s ease; }}
        .contact-links a:hover {{ color: #0056b3; text-decoration: underline; }}
        p {{ margin-bottom: 1em; }}
    </style>
</head>
<body>
    <header>
        <h1>{my_name}</h1>
        <nav>
            <a href="#about">About</a>
            <a href="#contact">Contact</a>
        </nav>
    </header>

    <div class="container">
        <section id="about" class="section">
            <h2>About Me</h2>
            <img src="{profile_image_url}" alt="Profile Picture of {my_name}" class="profile-img">
            <p>Hello! My name is {my_name}. I am a passionate and dedicated Python developer with experience in web development, data analysis, and automation. I enjoy crafting efficient and scalable solutions to real-world problems. My expertise spans across various Python frameworks and libraries, including Flask, Django, Pandas, and NumPy.</p>
            <p>I am always looking for opportunities to grow my skills, collaborate on innovative projects, and contribute to the tech community. Let's connect!</p>
        </section>

        <section id="contact" class="section">
            <h2>Contact Me</h2>
            <div class="contact-links">
                <p>Email: <a href="mailto:{my_email}">{my_email}</a></p>
                <p>LinkedIn: <a href="{my_linkedin_url}" target="_blank" rel="noopener noreferrer">My LinkedIn Profile</a></p>
                <p>GitHub: <a href="{my_github_url}" target="_blank" rel="noopener noreferrer">My GitHub Profile</a></p>
            </div>
        </section>
    </div>
</body>
</html>
"""

print(html_content)