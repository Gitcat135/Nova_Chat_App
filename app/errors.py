from flask import render_template
from app import app, db

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html', title='Page Not Found'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()  # Rollback the session to avoid any potential issues
    return render_template('500.html', title='Internal Server Error'), 500

@app.errorhandler(413)
def file_too_large(error):
    flash('That file is too large. The maximum size is 2 MB.', 'danger')
    return redirect(request.referrer or url_for('index'))