from app import db


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    tags = db.Column(db.String(100), nullable=False)  # e.g., "intelligence,strength"
    completed = db.Column(db.Boolean, default=False)


class SkillTree(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    points = db.Column(db.Integer, default=0)
    parent_id = db.Column(db.Integer, db.ForeignKey('skill_tree.id'))
    children = db.relationship('SkillTree', backref=db.backref('parent', remote_side=[id]))