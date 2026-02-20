from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    f'''<!doctype html>
    <html>
        <body>
        </body>
    </html>
    '''
    return render_template('index.html')

@app.route('/members_intro/')
def show_member():
    return render_template('members_intro.html')

@app.route('/album/')
def show_album():
    return render_template('album.html')

@app.route('/minji/')
def show_minji():
    return render_template('/member_detail/minji.html')

@app.route('/hanni/')
def show_hanni():
    return render_template('/member_detail/hanni.html')

@app.route('/danielle/')
def show_danielle():
    return render_template('/member_detail/danielle.html')

@app.route('/haerin/')
def show_haerin():
    return render_template('/member_detail/haerin.html')

@app.route('/hyein/')
def show_hyein():
    return render_template('/member_detail/hyein.html')

if __name__ == '__main__':
    app.run(debug=True, port=8080)
