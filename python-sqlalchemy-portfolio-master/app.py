from flask import (Flask, render_template, redirect, request, url_for)
from models import db, Project, app
import datetime


@app.route('/')
def index():
    projects = Project.query.all()
    return render_template('index.html', projects=projects)


@app.route('/projects/new', methods=['GET', 'POST'])
def add_project():
    if request.form:
        completed_str = request.form['date']
        new_project = Project(
            title=request.form['title'],
            completed=datetime.datetime.strptime(completed_str, '%Y-%m'),
            description=request.form['desc'],
            skills=request.form['skills'],
            git_link=request.form['github'])
        db.session.add(new_project)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('projectform.html', project={})


@app.route('/projects/<id>')
def project(id):
    project = Project.query.get_or_404(id)
    return render_template('detail.html', project=project)


@app.route('/projects/<id>/edit', methods=['GET', 'POST'])
def edit_project(id):
    project = Project.query.get_or_404(id)
    if request.form:
        project.title = request.form['title']
        completed_str = request.form['date']
        project.date = datetime.datetime.strptime(completed_str, '%Y-%m')
        project.description = request.form['desc']
        project.skills = request.form['skills']
        project.git_link = request.form['github']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('projectform.html', project=project)


@app.route('/projects/<id>/delete')
def delete_project(id):
    project = Project.query.get_or_404(id)
    db.session.delete(project)
    db.session.commit()
    return redirect(url_for('index'))


@app.route('/about')
def about():
    return render_template('about.html')


@app.errorhandler(404)
def not_found(error):
    return render_template('404.html', msg=error), 404


@app.context_processor
def inject_project():
    from models import Project
    return dict(projects=Project.query.all())


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=8000, host='127.0.0.1')
