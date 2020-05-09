from distutils.core import setup

setup(
    name = 'flyr',
    packages = ['flyr'],
    version = '0.4.0',
    license='EUPL v1.2',
    description = 'Flyr is a thermal data extractor for FLIR image written fully in Python, without depending on ExifTool.',
    author = 'Arthur Nieuwland',
    author_email = 'anieuwland@nimmerfort.eu',
    url = 'https://bitbucket.org/nimmerwoner/flyr/',
    project_urls = {
        'Issues': 'https://bitbucket.org/nimmerwoner/flyr/issues?status=new&status=open',
        'Releases': 'https://bitbucket.org/nimmerwoner/flyr/downloads/',
        'Author website': 'http://nimmerfort.eu'
    },
    download_url = 'https://bitbucket.org/nimmerwoner/flyr/downloads/flyr-v0.4.0.tar.gz',
    keywords = ['flir', 'thermography'],
    install_requires=[
        'numpy',
        'nptyping',
        'pillow',
    ],
    python_requires='>=3.5',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: Information Technology',
        'Intended Audience :: Science/Research',
        'License :: OSI Approved :: European Union Public Licence 1.2 (EUPL 1.2)',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',      #Specify which pyhton versions that you want to support
        'Programming Language :: Python :: 3.5',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Topic :: Multimedia :: Graphics',
        'Topic :: Scientific/Engineering',
        'Topic :: Scientific/Engineering :: Physics',
        'Topic :: Software Development :: Libraries',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Typing :: Typed',
    ],
)
