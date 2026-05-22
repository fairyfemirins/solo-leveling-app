from flask import Blueprint, render_template, request, redirect, url_for
from app.models import db, Task, SkillTree
from app.forms import TaskForm

main = Blueprint('main', __name__)


@main.route('/')
def index():
    tasks = Task.query.all()
    return render_template('index.html', tasks=tasks)


@main.route('/tasks', methods=['GET', 'POST'])
def tasks():
    form = TaskForm()
    if form.validate_on_submit():
        task = Task(
            title=form.title.data,
            description=form.description.data,
            tags=form.tags.data
        )
        db.session.add(task)
        db.session.commit()
        return redirect(url_for('main.tasks'))
    tasks = Task.query.all()
    return render_template('tasks.html', form=form, tasks=tasks)


@main.route('/skill-tree')
def skill_tree():
    skills = SkillTree.query.all()
    return render_template('skill_tree.html', skills=skills)