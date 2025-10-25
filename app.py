from flask import Flask, render_template_string, request, redirect, url_for, render_template, flash
from DAL import DataAccessLayer

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Initialize Data Access Layer
dal = DataAccessLayer()

# Base template with navigation
base_template = '''
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ title }}</title>
    <meta name="description" content="{{ description }}" />
    <link rel="icon" href="{{ url_for('static', filename='images/favicon.png') }}" sizes="32x32" type="image/png">
    <link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
  </head>
  <body>
    <a class="skip-link" href="#main-content">Skip to main content</a>
    <header class="site-header" role="banner">
      <div class="container nav">
        <a class="brand" href="{{ url_for('index') }}" data-nav>Surya Surapaneni</a>
        <nav aria-label="Primary" role="navigation">
          <ul>
            <li><a href="{{ url_for('index') }}" data-nav>Home</a></li>
            <li><a href="{{ url_for('about') }}" data-nav>About</a></li>
            <li><a href="{{ url_for('resume') }}" data-nav>Resume</a></li>
            <li><a href="{{ url_for('projects') }}" data-nav>Projects</a></li>
            <li><a href="{{ url_for('contact') }}" data-nav>Contact</a></li>
          </ul>
        </nav>
      </div>
    </header>

    <main id="main-content" tabindex="-1" class="container" role="main">
      {{ content | safe }}
    </main>

    <footer class="site-footer" role="contentinfo">
      <div class="container">
        <p>
          © 2025 Surya Surapaneni • Built with Flask •
          <span class="footer-links">
            <svg class="gh-icon" viewBox="0 0 16 16" aria-hidden="true" focusable="false">
              <path d="M8 .2a8 8 0 0 0-2.53 15.59c.4.07.55-.17.55-.38v-1.35c-2.24.49-2.71-1.08-2.71-1.08-.37-.94-.9-1.19-.9-1.19-.74-.5.06-.49.06-.49.82.06 1.25.86 1.25.86.73 1.24 1.92.88 2.38.67.07-.53.29-.88.52-1.09-1.79-.2-3.68-.9-3.68-4a3.14 3.14 0 0 1 .84-2.18 2.9 2.9 0 0 1 .08-2.15s.67-.21 2.2.83a7.58 7.58 0 0 1 2-.27c.68 0 1.37.09 2 .27 1.53-1.04 2.2-.83 2.2-.83.3.77.11 1.68.06 1.86.52.58.83 1.33.83 2.18 0 3.1-1.9 3.79-3.71 3.99.3.26.56.78.56 1.58v2.34c0 .21.14.46.56.38A8 8 0 0 0 8 .2Z"/>
            </svg>
            <a href="https://github.com/sks-yeeeeeeeeeeeee/personalsite"
               target="_blank" rel="noopener"
               aria-label="View this website's repository on GitHub">
              GitHub repo
            </a>
          </span>
        </p>
      </div>
    </footer>

    <script>document.getElementById('year').textContent = new Date().getFullYear();</script>
  </body>
</html>
'''

@app.route('/')
def index():
    content = '''
    <section class="hero grid grid-2">
      <div>
        <header>
          <h1>Surya Surapaneni</h1>
          <p class="lead">MSIS @ Kelley — Finance-to-Strategy, with an AI edge.</p>
        </header>
        <p class="lead">I apply a strategy lens to financial contexts and turn analytics into action—comfortable with SQL/Python and hands-on AI experimentation.</p>
        <div class="card-actions">
          <a class="btn primary" href="{{ url_for('resume') }}">View Resume</a>
          <a class="btn" href="{{ url_for('contact') }}">Contact Me</a>
        </div>
      </div>
      <div>
        <img id="headshot" class="avatar square" src="{{ url_for('static', filename='images/headshotsurya.jpg') }}" alt="Headshot of Surya Surapaneni">
      </div>
    </section>

    <section aria-labelledby="exp-hl">
      <header>
        <h2 id="exp-hl">Experience highlights</h2>
      </header>
      <ul class="list">
        <li>Strategy perspective grounded in finance fundamentals</li>
        <li>Analytics with SQL/Python; pragmatic dashboards and metrics</li>
        <li>Active AI experimentation for faster decisions</li>
      </ul>
    </section>

    <section aria-labelledby="feat-proj">
      <header>
        <h2 id="feat-proj">Featured projects</h2>
      </header>
      <div class="grid grid-2">
        <article class="card">
          <img class="thumb" src="{{ url_for('static', filename='images/analytics-final.svg') }}" alt="Abstract thumbnail representing analytics operations dashboard" />
          <h3>Case Analytics Ops Dashboard</h3>
          <p>Pipeline and KPIs to compress decision cycles; SQL/Python with clear stakeholder views.</p>
          <div class="card-actions">
            <a class="btn" href="{{ url_for('projects') }}">Explore Projects</a>
          </div>
        </article>
        <article class="card">
          <img class="thumb" src="{{ url_for('static', filename='images/project2.svg') }}" alt="Abstract thumbnail representing AI strategy simulator" />
          <h3>AI Strategy Simulator</h3>
          <p>Scenario inputs with a lightweight scoring model to prioritize initiatives and reduce time-to-insight.</p>
          <div class="card-actions">
            <a class="btn" href="{{ url_for('projects') }}">Explore Projects</a>
          </div>
        </article>
      </div>
    </section>
    '''
    # First render the content to process url_for calls
    rendered_content = render_template_string(content)
    return render_template_string(base_template, 
                                title="Surya Surapaneni — Strategy-minded MSIS",
                                description="MSIS @ Kelley. Finance-to-Strategy with an AI edge. Professional portfolio of Surya Surapaneni.",
                                content=rendered_content)

@app.route('/about')
def about():
    content = '''
    <header>
      <h1>About</h1>
      <p class="lead">MSIS @ Kelley — Finance-to-Strategy, with an AI edge.</p>
    </header>

    <section class="grid grid-2" aria-labelledby="bio">
      <div>
        <img id="headshot" class="avatar xl" src="{{ url_for('static', filename='images/headshotsurya.jpg') }}" alt="Headshot of Surya Surapaneni">
      </div>
      <div>
        <h2 id="bio">Professional bio</h2>
        <p>I combine a finance background with a strategy mindset, currently pursuing MSIS at Kelley. I enjoy translating analytics into decisions, building pragmatic dashboards, and experimenting with AI to accelerate insights.</p>
        <p>Outside of work, you might find me golfing, playing chess, or traveling.</p>

        <section aria-labelledby="skills">
          <h2 id="skills">Skills</h2>
          <p>
            <span class="badge">Finance</span>
            <span class="badge">SQL</span>
            <span class="badge">Python</span>
            <span class="badge">HTML/CSS/JS</span>
            <span class="badge">SAP basics</span>
            <span class="badge">RPA awareness</span>
            <span class="badge">Product/Strategy</span>
          </p>
        </section>

        <section aria-labelledby="awards">
          <h2 id="awards">Awards</h2>
          <ul class="list">
            <li>5th place, DECA Financial Consulting (HS junior year)</li>
          </ul>
        </section>

        <div class="card-actions">
          <a class="btn primary" href="{{ url_for('resume') }}">View Resume</a>
          <a class="btn" href="{{ url_for('projects') }}">See Projects</a>
        </div>
      </div>
    </section>
    '''
    # First render the content to process url_for calls
    rendered_content = render_template_string(content)
    return render_template_string(base_template,
                                title="About — Surya Surapaneni",
                                description="About Surya Surapaneni — MSIS @ Kelley, finance background, strategy focus, AI experimentation.",
                                content=rendered_content)

@app.route('/resume')
def resume():
    content = '''
    <header>
      <h1>Resume</h1>
      <p class="lead">MSIS @ Kelley — Finance-to-Strategy, with an AI edge.</p>
    </header>

    <section class="resume-section" aria-labelledby="education">
      <h2 id="education">Education</h2>
      <div class="card">
        <h3>Kelley School of Business — MSIS</h3>
        <p class="muted">Focus: Analytics, Product, and Strategy</p>
      </div>
    </section>

    <section class="resume-section" aria-labelledby="experience">
      <h2 id="experience">Experience</h2>
      <div class="card">
        <h3>Business/Strategy Intern — Example Company</h3>
        <ul class="list">
          <li>Analyzed financial data to inform product strategy priorities.</li>
          <li>Built a dashboard to track KPIs and reduce decision time.</li>
          <li>Collaborated with cross-functional teams to align metrics to goals.</li>
        </ul>
      </div>
      <div class="card">
        <h3>Operations/Analytics Intern — Example Org</h3>
        <ul class="list">
          <li>Developed SQL/Python scripts to clean and join datasets.</li>
          <li>Prototyped an AI-assisted analysis workflow for faster insights.</li>
          <li>Presented findings to stakeholders with clear, actionable recommendations.</li>
        </ul>
      </div>
    </section>

    <section class="resume-section" aria-labelledby="skills">
      <h2 id="skills">Skills</h2>
      <p>
        <span class="badge">Finance</span>
        <span class="badge">SQL</span>
        <span class="badge">Python</span>
        <span class="badge">HTML/CSS/JS</span>
        <span class="badge">SAP basics</span>
        <span class="badge">RPA awareness</span>
        <span class="badge">Product/Strategy</span>
      </p>
    </section>
    '''
    return render_template_string(base_template,
                                title="Resume — Surya Surapaneni",
                                description="Accessible HTML resume for Surya Surapaneni — Education, Experience, Skills.",
                                content=content)

@app.route('/projects')
def projects():
    """Display all projects from the database."""
    projects = dal.get_all_projects()
    available_images = dal.get_available_images()
    return render_template('projects.html', 
                         projects=projects, 
                         available_images=available_images,
                         title="Projects — Surya Surapaneni",
                         description="Projects by Surya Surapaneni — finance to strategy to AI/analytics.")

@app.route('/projects/add', methods=['POST'])
def add_project():
    """Add a new project to the database."""
    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    image_filename = request.form.get('image_filename', '').strip()
    
    # Basic validation
    if not title or not description or not image_filename:
        flash('Please fill in all required fields.', 'error')
        return redirect(url_for('projects'))
    
    if len(description) < 10:
        flash('Description must be at least 10 characters long.', 'error')
        return redirect(url_for('projects'))
    
    try:
        dal.add_project(title, description, image_filename)
        flash('Project added successfully!', 'success')
    except Exception as e:
        flash(f'Error adding project: {str(e)}', 'error')
    
    return redirect(url_for('projects'))

@app.route('/projects/<int:project_id>/edit')
def edit_project(project_id):
    """Display the edit project form."""
    project = dal.get_project_by_id(project_id)
    if not project:
        flash('Project not found.', 'error')
        return redirect(url_for('projects'))
    
    available_images = dal.get_available_images()
    return render_template('edit_project.html',
                         project=project,
                         available_images=available_images,
                         title=f"Edit {project['title']} — Surya Surapaneni",
                         description=f"Edit project: {project['title']}")

@app.route('/projects/<int:project_id>/update', methods=['POST'])
def update_project(project_id):
    """Update an existing project."""
    project = dal.get_project_by_id(project_id)
    if not project:
        flash('Project not found.', 'error')
        return redirect(url_for('projects'))
    
    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    image_filename = request.form.get('image_filename', '').strip()
    
    # Basic validation
    if not title or not description or not image_filename:
        flash('Please fill in all required fields.', 'error')
        return redirect(url_for('edit_project', project_id=project_id))
    
    if len(description) < 10:
        flash('Description must be at least 10 characters long.', 'error')
        return redirect(url_for('edit_project', project_id=project_id))
    
    try:
        success = dal.update_project(project_id, title, description, image_filename)
        if success:
            flash('Project updated successfully!', 'success')
            return redirect(url_for('projects'))
        else:
            flash('Project not found.', 'error')
    except Exception as e:
        flash(f'Error updating project: {str(e)}', 'error')
    
    return redirect(url_for('edit_project', project_id=project_id))

@app.route('/projects/<int:project_id>/delete', methods=['POST'])
def delete_project(project_id):
    """Delete a project from the database."""
    try:
        success = dal.delete_project(project_id)
        if success:
            flash('Project deleted successfully!', 'success')
        else:
            flash('Project not found.', 'error')
    except Exception as e:
        flash(f'Error deleting project: {str(e)}', 'error')
    
    return redirect(url_for('projects'))

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()
        
        # Basic validation
        if not name or not email or not message or len(message) < 20:
            return render_template_string(base_template,
                                        title="Contact — Surya Surapaneni",
                                        description="Contact Surya Surapaneni — email, LinkedIn, phone, and a simple form.",
                                        content=get_contact_content(True))
        
        # Redirect to thank you page
        first_name = name.split(' ')[0]
        return redirect(url_for('thank_you', name=first_name))
    
    return render_template_string(base_template,
                                title="Contact — Surya Surapaneni",
                                description="Contact Surya Surapaneni — email, LinkedIn, phone, and a simple form.",
                                content=get_contact_content(False))

def get_contact_content(has_errors=False):
    error_class = 'error' if has_errors else ''
    return f'''
    <header>
      <h1>Contact</h1>
      <p class="lead">I'd be glad to connect. Email, LinkedIn, or the form below all work.</p>
      <p>
        <strong>Email:</strong> <a href="mailto:sksurapa@iu.edu">sksurapa@iu.edu</a><br>
        <strong>LinkedIn:</strong> <a href="https://www.linkedin.com/in/suryasurapaneni/" target="_blank" rel="noopener">linkedin.com/in/suryasurapaneni</a><br>
        <strong>Phone:</strong> (317) 748-2929
      </p>
    </header>

    <section aria-labelledby="contact-form-title">
      <h2 id="contact-form-title">Send a message</h2>
      <form method="POST" novalidate>
        <div class="field">
          <label for="name">Name <span aria-hidden="true">*</span></label>
          <input id="name" name="name" type="text" required autocomplete="name" aria-describedby="error-name">
          <div id="error-name" class="error status" role="status" aria-live="polite" {'hidden' if not has_errors else ''}>Please enter your name.</div>
        </div>
        <div class="field">
          <label for="email">Email <span aria-hidden="true">*</span></label>
          <input id="email" name="email" type="email" required autocomplete="email" inputmode="email" aria-describedby="error-email">
          <div id="error-email" class="error status" role="status" aria-live="polite" {'hidden' if not has_errors else ''}>Please enter a valid email address.</div>
        </div>
        <div class="field">
          <label for="message">Message <span aria-hidden="true">*</span></label>
          <textarea id="message" name="message" minlength="20" required aria-describedby="error-message"></textarea>
          <div id="error-message" class="error status" role="status" aria-live="polite" {'hidden' if not has_errors else ''}>Message should be at least 20 characters.</div>
          <div class="help">We'll only use your info to reply.</div>
        </div>
        <button class="btn primary" type="submit">Send</button>
      </form>
    </section>
    '''

@app.route('/thank-you')
def thank_you():
    name = request.args.get('name', 'there')
    content = f'''
    <header>
      <h1>Thank you</h1>
      <p>Thanks, <strong>{name}</strong>! I'll reply within 48 hours.</p>
    </header>
    <div class="card-actions">
      <a class="btn" href="{{ url_for('index') }}">Home</a>
      <a class="btn" href="{{ url_for('contact') }}">Back to Contact</a>
    </div>
    '''
    return render_template_string(base_template,
                                title="Thank You — Surya Surapaneni",
                                description="Thanks for reaching out to Surya Surapaneni.",
                                content=content)

@app.route('/projects/case-analytics-ops')
def case_analytics_ops():
    content = '''
    <header>
      <h1>Project Brief: Case Analytics Ops Dashboard</h1>
      <p class="muted">Ops dashboard linking case flow, bottlenecks, and KPIs.</p>
      <p><img class="thumb" src="{{ url_for('static', filename='images/analytics-final.svg') }}" alt="Analytics dashboard thumbnail"></p>
    </header>

    <section aria-labelledby="problem">
      <h2 id="problem">Problem framing</h2>
      <p>Stakeholders lacked a consolidated view of case lifecycle metrics. Decisions were slowed by scattered spreadsheets and late KPIs.</p>
    </section>

    <section aria-labelledby="approach">
      <h2 id="approach">Approach</h2>
      <ul class="list">
        <li>Built a small pipeline to ingest CSV/exports; cleaned and joined in SQL/Python.</li>
        <li>Selected KPIs focused on leading indicators rather than lagging outcomes.</li>
        <li>Delivered pragmatic visuals (status, throughput, aging) for weekly reviews.</li>
      </ul>
    </section>

    <section aria-labelledby="outcomes">
      <h2 id="outcomes">Outcomes</h2>
      <ul class="list">
        <li>Improved decision cycle speed by ~12–18% (faster standups and handoffs).</li>
        <li>Better surfacing of bottlenecks with clear ownership and next steps.</li>
      </ul>
    </section>

    <section aria-labelledby="role">
      <h2 id="role">Role</h2>
      <p>Analyst → strategist: translated needs, defined KPIs, implemented pipeline, iterated with stakeholders.</p>
    </section>

    <section aria-labelledby="next">
      <h2 id="next">Next steps</h2>
      <ul class="list">
        <li>Automate refresh schedule and add SLA alerts.</li>
        <li>Extend drilldowns to root-cause patterns (time-of-week, owner load).</li>
      </ul>
    </section>

    <div class="card-actions">
      <a class="btn" href="{{ url_for('projects') }}">Back to Projects</a>
    </div>
    '''
    # First render the content to process url_for calls
    rendered_content = render_template_string(content)
    return render_template_string(base_template,
                                title="Project Brief — Case Analytics Ops Dashboard",
                                description="Brief for Case Analytics Ops Dashboard: problem, approach, outcomes, role, next steps.",
                                content=rendered_content)

@app.route('/projects/ai-strategy-simulator')
def ai_strategy_simulator():
    content = '''
    <header>
      <h1>Project Brief: AI Strategy Simulator</h1>
      <p class="muted">Scenario inputs with a simple scoring model to prioritize AI initiatives.</p>
      <p><img class="thumb" src="{{ url_for('static', filename='images/project2.svg') }}" alt="AI strategy simulator thumbnail"></p>
    </header>

    <section aria-labelledby="scenarios">
      <h2 id="scenarios">Scenario inputs</h2>
      <p>Inputs included business value, feasibility, data readiness, and risk. We assigned weights to reflect strategic priorities and recalibrated with stakeholders.</p>
    </section>

    <section aria-labelledby="model">
      <h2 id="model">Simple scoring model</h2>
      <p>The model applied normalized scores with weighted sums to produce an overall priority score. The intent was speed and clarity—not perfection.</p>
    </section>

    <section aria-labelledby="insights">
      <h2 id="insights">Insights and prioritization</h2>
      <ul class="list">
        <li>Clarified top 3 initiatives for pilot resourcing.</li>
        <li>Surfaced data-readiness gaps to unblock next steps.</li>
      </ul>
    </section>

    <section aria-labelledby="metrics">
      <h2 id="metrics">Metrics</h2>
      <ul class="list">
        <li>Reduced time-to-insight for early-stage strategy sessions.</li>
        <li>Improved cross-functional alignment with transparent criteria.</li>
      </ul>
    </section>

    <section aria-labelledby="role">
      <h2 id="role">Role</h2>
      <p>Defined criteria with stakeholders, implemented a lightweight model in JavaScript, facilitated prioritization workshops.</p>
    </section>

    <section aria-labelledby="limits">
      <h2 id="limits">Limitations</h2>
      <p>Heuristic weights and limited datasets; designed to inform—not replace—judgment. Future work: sensitivity analysis and richer scenario data.</p>
    </section>

    <div class="card-actions">
      <a class="btn" href="{{ url_for('projects') }}">Back to Projects</a>
    </div>
    '''
    # First render the content to process url_for calls
    rendered_content = render_template_string(content)
    return render_template_string(base_template,
                                title="Project Brief — AI Strategy Simulator",
                                description="Brief for AI Strategy Simulator: scenarios, scoring model, insights, metrics, role, limitations.",
                                content=rendered_content)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
