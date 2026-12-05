import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config(object):
    """Base configuration class."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hard-to-guess'

    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Mail configuration
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 25)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS') is not None
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    ADMINS = os.environ.get('ADMINS')

    # Pagination configuration
    # Provide a default value (e.g., 10) if POSTS_PER_PAGE is not set in your environment
    POSTS_PER_PAGE = int(os.environ.get('POSTS_PER_PAGE', 10))

    # Flask rejects any request bigger than this (2 MB) with a 413 error
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
    # Where uploaded photos are saved on disk
    PROFILE_PICS_FOLDER = os.path.join(basedir, 'app', 'static', 'img', 'profile_pics')
    # File types we accept
    ALLOWED_IMAGE_EXTENSIONS = ['jpg', 'jpeg', 'png', 'gif']
    # Photos are shrunk to fit inside this box (width, height) in pixels
    PROFILE_PIC_SIZE = (200, 200)