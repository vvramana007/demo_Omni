# Create the complete HTML structure for the AI agents startup website
html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AgentFlow - The AI Agent Platform for Business Automation</title>
    <meta name="description" content="Build, deploy, and scale AI agents for your business processes. Automate workflows with intelligent agents designed for enterprise reliability.">
    <link rel="stylesheet" href="style.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body>
    <!-- Navigation -->
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-logo">
                <h2>AgentFlow</h2>
            </div>
            <ul class="nav-menu">
                <li class="nav-item">
                    <a href="#solutions" class="nav-link">Solutions</a>
                </li>
                <li class="nav-item">
                    <a href="#platform" class="nav-link">Platform</a>
                </li>
                <li class="nav-item">
                    <a href="#pricing" class="nav-link">Pricing</a>
                </li>
                <li class="nav-item">
                    <a href="#contact" class="nav-link">Contact</a>
                </li>
                <li class="nav-item">
                    <a href="#demo" class="nav-link cta-button">Get Demo</a>
                </li>
            </ul>
            <div class="hamburger">
                <span class="bar"></span>
                <span class="bar"></span>
                <span class="bar"></span>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <section class="hero">
        <div class="hero-container">
            <div class="hero-content">
                <h1>The AI Agent Platform for <span class="gradient-text">Business Automation</span></h1>
                <p class="hero-subtitle">Transform your business processes with intelligent AI agents. Build, deploy, and scale automation solutions that work 24/7.</p>
                <div class="hero-buttons">
                    <a href="#demo" class="btn primary">Start Building</a>
                    <a href="#solutions" class="btn secondary">View Solutions</a>
                </div>
                <div class="trusted-by">
                    <p>Trusted by leading companies</p>
                    <div class="company-logos">
                        <div class="logo-placeholder">TechCorp</div>
                        <div class="logo-placeholder">InnovateLabs</div>
                        <div class="logo-placeholder">DataFlow</div>
                        <div class="logo-placeholder">AutoSys</div>
                    </div>
                </div>
            </div>
            <div class="hero-visual">
                <div class="floating-card card-1">
                    <i class="fas fa-robot"></i>
                    <span>HR Agent</span>
                </div>
                <div class="floating-card card-2">
                    <i class="fas fa-chart-line"></i>
                    <span>Analytics Agent</span>
                </div>
                <div class="floating-card card-3">
                    <i class="fas fa-envelope"></i>
                    <span>Email Agent</span>
                </div>
            </div>
        </div>
    </section>

    <!-- Solutions Section -->
    <section id="solutions" class="solutions">
        <div class="container">
            <div class="section-header">
                <h2>Pre-built AI Agents for Every Business Function</h2>
                <p>Deploy production-ready AI agents tailored to your industry needs</p>
            </div>
            <div class="solutions-grid">
                <div class="solution-category">
                    <h3>Human Resources</h3>
                    <div class="agent-cards">
                        <div class="agent-card">
                            <i class="fas fa-user-plus"></i>
                            <h4>Hiring Assistant</h4>
                            <p>Automate candidate screening and interview scheduling</p>
                        </div>
                        <div class="agent-card">
                            <i class="fas fa-clipboard-list"></i>
                            <h4>Performance Review Agent</h4>
                            <p>Generate comprehensive performance evaluations</p>
                        </div>
                        <div class="agent-card">
                            <i class="fas fa-graduation-cap"></i>
                            <h4>Learning & Development</h4>
                            <p>Create personalized training programs</p>
                        </div>
                    </div>
                </div>
                
                <div class="solution-category">
                    <h3>Marketing & Sales</h3>
                    <div class="agent-cards">
                        <div class="agent-card">
                            <i class="fas fa-bullhorn"></i>
                            <h4>Content Generator</h4>
                            <p>Create engaging blog posts and social content</p>
                        </div>
                        <div class="agent-card">
                            <i class="fas fa-phone"></i>
                            <h4>Sales Dialer</h4>
                            <p>Automated outreach and lead qualification</p>
                        </div>
                        <div class="agent-card">
                            <i class="fas fa-search"></i>
                            <h4>SEO Optimizer</h4>
                            <p>Optimize content for search engines</p>
                        </div>
                    </div>
                </div>

                <div class="solution-category">
                    <h3>Customer Support</h3>
                    <div class="agent-cards">
                        <div class="agent-card">
                            <i class="fas fa-comments"></i>
                            <h4>Support Chatbot</h4>
                            <p>24/7 customer query resolution</p>
                        </div>
                        <div class="agent-card">
                            <i class="fas fa-ticket-alt"></i>
                            <h4>Ticket Manager</h4>
                            <p>Intelligent ticket routing and prioritization</p>
                        </div>
                        <div class="agent-card">
                            <i class="fas fa-smile"></i>
                            <h4>Sentiment Analyzer</h4>
                            <p>Monitor customer satisfaction in real-time</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Platform Features -->
    <section id="platform" class="platform">
        <div class="container">
            <div class="section-header">
                <h2>Why Choose AgentFlow?</h2>
                <p>Built for enterprise reliability and rapid deployment</p>
            </div>
            <div class="features-grid">
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-rocket"></i>
                    </div>
                    <h3>Deploy in Days</h3>
                    <p>Get your AI agents production-ready in days, not months. Our platform streamlines the entire deployment process.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-shield-alt"></i>
                    </div>
                    <h3>Enterprise Security</h3>
                    <p>Bank-grade security with complete data privacy. Your information stays within your infrastructure.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-cogs"></i>
                    </div>
                    <h3>No-Code Platform</h3>
                    <p>Build sophisticated AI agents without programming. Visual workflow builder for business users.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-chart-bar"></i>
                    </div>
                    <h3>Real-time Analytics</h3>
                    <p>Monitor agent performance with detailed metrics and insights. Optimize for better results.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-puzzle-piece"></i>
                    </div>
                    <h3>Easy Integrations</h3>
                    <p>Connect with your existing tools and systems. 100+ pre-built integrations available.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-users"></i>
                    </div>
                    <h3>24/7 Support</h3>
                    <p>Expert support team available round the clock. Get help when you need it most.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Testimonials -->
    <section class="testimonials">
        <div class="container">
            <div class="section-header">
                <h2>What Our Customers Say</h2>
            </div>
            <div class="testimonial-grid">
                <div class="testimonial-card">
                    <div class="stars">★★★★★</div>
                    <p>"AgentFlow transformed our HR processes. We reduced hiring time by 70% with their AI agents."</p>
                    <div class="testimonial-author">
                        <div class="author-info">
                            <h4>Sarah Chen</h4>
                            <span>HR Director, TechCorp</span>
                        </div>
                    </div>
                </div>
                <div class="testimonial-card">
                    <div class="stars">★★★★★</div>
                    <p>"The platform's ease of use is incredible. We had our first agent running in just 2 days."</p>
                    <div class="testimonial-author">
                        <div class="author-info">
                            <h4>Mike Johnson</h4>
                            <span>CTO, InnovateLabs</span>
                        </div>
                    </div>
                </div>
                <div class="testimonial-card">
                    <div class="stars">★★★★★</div>
                    <p>"Customer satisfaction improved by 85% after deploying their support agents."</p>
                    <div class="testimonial-author">
                        <div class="author-info">
                            <h4>Emma Davis</h4>
                            <span>Customer Success Manager, DataFlow</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Pricing -->
    <section id="pricing" class="pricing">
        <div class="container">
            <div class="section-header">
                <h2>Simple, Transparent Pricing</h2>
                <p>Choose the plan that fits your business needs</p>
            </div>
            <div class="pricing-grid">
                <div class="pricing-card">
                    <h3>Starter</h3>
                    <div class="price">$99<span>/month</span></div>
                    <ul class="features-list">
                        <li>Up to 3 AI agents</li>
                        <li>5,000 monthly interactions</li>
                        <li>Basic integrations</li>
                        <li>Email support</li>
                    </ul>
                    <a href="#demo" class="btn secondary full-width">Get Started</a>
                </div>
                <div class="pricing-card popular">
                    <div class="popular-badge">Most Popular</div>
                    <h3>Professional</h3>
                    <div class="price">$299<span>/month</span></div>
                    <ul class="features-list">
                        <li>Up to 10 AI agents</li>
                        <li>25,000 monthly interactions</li>
                        <li>Advanced integrations</li>
                        <li>Priority support</li>
                        <li>Custom workflows</li>
                    </ul>
                    <a href="#demo" class="btn primary full-width">Get Started</a>
                </div>
                <div class="pricing-card">
                    <h3>Enterprise</h3>
                    <div class="price">Custom</div>
                    <ul class="features-list">
                        <li>Unlimited AI agents</li>
                        <li>Unlimited interactions</li>
                        <li>Custom integrations</li>
                        <li>Dedicated support</li>
                        <li>White-label options</li>
                    </ul>
                    <a href="#contact" class="btn secondary full-width">Contact Us</a>
                </div>
            </div>
        </div>
    </section>

    <!-- CTA Section -->
    <section class="cta-section">
        <div class="container">
            <div class="cta-content">
                <h2>Ready to Transform Your Business?</h2>
                <p>Join thousands of companies already using AgentFlow to automate their processes</p>
                <div class="cta-buttons">
                    <a href="#demo" class="btn primary large">Start Free Trial</a>
                    <a href="#contact" class="btn secondary large">Schedule Demo</a>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>AgentFlow</h3>
                    <p>Building the future of business automation with intelligent AI agents.</p>
                    <div class="social-links">
                        <a href="#"><i class="fab fa-twitter"></i></a>
                        <a href="#"><i class="fab fa-linkedin"></i></a>
                        <a href="#"><i class="fab fa-github"></i></a>
                    </div>
                </div>
                <div class="footer-section">
                    <h4>Product</h4>
                    <ul>
                        <li><a href="#solutions">Solutions</a></li>
                        <li><a href="#platform">Platform</a></li>
                        <li><a href="#pricing">Pricing</a></li>
                        <li><a href="#">Documentation</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h4>Company</h4>
                    <ul>
                        <li><a href="#">About Us</a></li>
                        <li><a href="#">Careers</a></li>
                        <li><a href="#">Blog</a></li>
                        <li><a href="#contact">Contact</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h4>Support</h4>
                    <ul>
                        <li><a href="#">Help Center</a></li>
                        <li><a href="#">Community</a></li>
                        <li><a href="#">Status</a></li>
                        <li><a href="#">Privacy Policy</a></li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2025 AgentFlow. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>'''

# Save the HTML file
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ index.html created successfully!")