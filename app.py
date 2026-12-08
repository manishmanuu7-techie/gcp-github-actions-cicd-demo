
from flask import Flask, jsonify
import os
from html import escape

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/")
def home():

    version = escape(APP_VERSION)

    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <title>GCP CI/CD Demo</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', Arial, sans-serif;
                background: linear-gradient(
                    135deg,
                    #0f172a,
                    #172554,
                    #312e81
                );
                color: white;
                min-height: 100vh;
            }

            .navbar {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 25px 8%;
                border-bottom: 1px solid rgba(255,255,255,0.1);
            }

            .logo {
                font-size: 23px;
                font-weight: bold;
                letter-spacing: 1px;
            }

            .logo span {
                color: #60a5fa;
            }

            .status {
                background: rgba(34,197,94,0.15);
                color: #86efac;
                padding: 9px 18px;
                border-radius: 30px;
                font-size: 13px;
                border: 1px solid rgba(34,197,94,0.3);
            }

            .hero {
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 50px;
                padding: 90px 10%;
                min-height: 480px;
            }

            .hero-content {
                max-width: 550px;
            }

            .tag {
                display: inline-block;
                background: rgba(96,165,250,0.15);
                color: #93c5fd;
                padding: 9px 16px;
                border-radius: 25px;
                font-size: 13px;
                margin-bottom: 25px;
            }

            h1 {
                font-size: clamp(38px, 5vw, 58px);
                line-height: 1.15;
                margin-bottom: 22px;
            }

            h1 span {
                color: #60a5fa;
            }

            .description {
                color: #cbd5e1;
                font-size: 17px;
                line-height: 1.8;
                margin-bottom: 30px;
            }

            .button {
                display: inline-block;
                background: linear-gradient(
                    90deg,
                    #2563eb,
                    #7c3aed
                );
                padding: 14px 27px;
                border-radius: 9px;
                color: white;
                text-decoration: none;
                font-weight: 600;
                transition: 0.3s;
            }

            .button:hover {
                transform: translateY(-3px);
                box-shadow: 0 8px 25px rgba(59,130,246,0.4);
            }

            .hero-image {
                width: 42%;
                max-width: 440px;
                min-width: 260px;
                filter: drop-shadow(0 15px 35px rgba(59,130,246,0.2));
            }

            .section {
                padding: 25px 10% 80px;
            }

            .section-title {
                text-align: center;
                font-size: 30px;
                margin-bottom: 12px;
            }

            .section-subtitle {
                text-align: center;
                color: #94a3b8;
                margin-bottom: 40px;
            }

            .cards {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 25px;
            }

            .card {
                background: rgba(255,255,255,0.07);
                border: 1px solid rgba(255,255,255,0.12);
                padding: 30px;
                border-radius: 16px;
                backdrop-filter: blur(12px);
                transition: 0.3s;
            }

            .card:hover {
                transform: translateY(-6px);
                background: rgba(255,255,255,0.12);
            }

            .card-icon {
                font-size: 35px;
                margin-bottom: 18px;
            }

            .card h3 {
                margin-bottom: 12px;
                font-size: 20px;
            }

            .card p {
                color: #cbd5e1;
                line-height: 1.7;
                font-size: 14px;
            }

            .version {
                color: #93c5fd;
                font-weight: bold;
            }

            footer {
                text-align: center;
                padding: 25px;
                color: #94a3b8;
                border-top: 1px solid rgba(255,255,255,0.1);
                font-size: 13px;
            }

            @media (max-width: 800px) {
                .hero {
                    flex-direction: column;
                    text-align: center;
                    padding: 65px 7%;
                }

                .hero-image {
                    width: 75%;
                }

                .cards {
                    grid-template-columns: 1fr;
                }

                .navbar {
                    padding: 20px 6%;
                }
            }
        </style>
    </head>

    <body>

        <nav class="navbar">
            <div class="logo">CLOUD<span>TECH</span></div>
            <div class="status">● Application Running</div>
        </nav>

        <section class="hero">

            <div class="hero-content">

                <div class="tag">
                    ☁ GOOGLE CLOUD PLATFORM
                </div>

                <h1>
                    Welcome to the
                    <span>Cloud Demo.</span>
                </h1>

                <p class="description">
                    Experience automated application deployment
                    powered by GitHub Actions, Docker and Google
                    Cloud Run. Built to demonstrate modern DevOps
                    and CI/CD practices.
                </p>

                <a href="/health" class="button">
                    Check Application Health →
                </a>

            </div>

            <svg class="hero-image"
                 viewBox="0 0 420 340"
                 xmlns="http://www.w3.org/2000/svg">

                <defs>
                    <linearGradient id="cloudGradient"
                        x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0%" stop-color="#93c5fd"/>
                        <stop offset="100%" stop-color="#6366f1"/>
                    </linearGradient>

                    <linearGradient id="boxGradient"
                        x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0%" stop-color="#2563eb"/>
                        <stop offset="100%" stop-color="#7c3aed"/>
                    </linearGradient>
                </defs>

                <!-- Cloud -->
                <path d="M105 155
                    C55 155 55 85 110 80
                    C125 20 225 20 250 85
                    C320 65 350 155 290 170
                    L110 170 Z"
                    fill="url(#cloudGradient)"
                    opacity="0.95"/>

                <!-- Cloud details -->
                <text x="165" y="125"
                    fill="#ffffff"
                    font-size="24"
                    font-weight="bold"
                    text-anchor="middle">
                    CLOUD
                </text>

                <!-- Connection lines -->
                <path d="M200 170 L200 210"
                    stroke="#93c5fd"
                    stroke-width="3"
                    stroke-dasharray="6 5"/>

                <!-- Deployment box -->
                <rect x="125" y="215"
                    width="150" height="75"
                    rx="13"
                    fill="url(#boxGradient)"
                    stroke="#93c5fd"
                    stroke-width="1.5"/>

                <text x="200" y="246"
                    fill="white"
                    font-size="15"
                    text-anchor="middle"
                    font-weight="bold">
                    CI / CD
                </text>

                <text x="200" y="268"
                    fill="#dbeafe"
                    font-size="12"
                    text-anchor="middle">
                    DEPLOYMENT
                </text>

                <!-- Decorative circles -->
                <circle cx="65" cy="65" r="6"
                    fill="#60a5fa"/>

                <circle cx="340" cy="100" r="9"
                    fill="#a78bfa"/>

                <circle cx="330" cy="240" r="5"
                    fill="#93c5fd"/>

                <circle cx="80" cy="260" r="8"
                    fill="#818cf8"/>

            </svg>

        </section>

        <section class="section">

            <h2 class="section-title">
                Our Technology Stack
            </h2>

            <p class="section-subtitle">
                Powered by modern cloud and DevOps technologies
            </p>

            <div class="cards">

                <div class="card">
                    <div class="card-icon">⚙️</div>
                    <h3>GitHub Actions</h3>
                    <p>
                        Automated CI/CD pipeline for building,
                        testing and deploying applications
                        directly from GitHub.
                    </p>
                </div>

                <div class="card">
                    <div class="card-icon">🐳</div>
                    <h3>Docker</h3>
                    <p>
                        Containerized application deployment
                        ensuring consistent environments
                        across development and production.
                    </p>
                </div>

                <div class="card">
                    <div class="card-icon">☁️</div>
                    <h3>Google Cloud Run</h3>
                    <p>
                        Fully managed serverless platform
                        that runs our containerized Flask
                        application.
                    </p>
                </div>

            </div>

            <div class="card" style="margin-top: 25px; text-align: center;">
                <h3>Application Information</h3>
                <p style="margin-top: 12px;">
                    Platform: Google Cloud Run
                </p>
                <p>
                    Framework: Python Flask
                </p>
                <p>
                    Application Version:
                    <span class="version">VERSION_PLACEHOLDER</span>
                </p>
                <p>
                    Status: Successfully Deployed
                </p>
            </div>

        </section>

        <footer>
            © 2026 CloudTech | GCP CI/CD Pipeline Demo
            <br><br>
            Built with Flask | Docker | GitHub Actions
        </footer>

    </body>
    </html>
    """.replace("VERSION_PLACEHOLDER", version)


@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "application": "gcp-github-actions-cicd-demo",
        "version": APP_VERSION
    }), 200


@app.route("/version")
def version():
    return jsonify({
        "version": APP_VERSION
    }), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
