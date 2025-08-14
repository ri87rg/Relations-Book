from flask import Flask, render_template, request, redirect, url_for, session
import os
import secrets
from main_project import friendsbook

app = Flask(__name__)

app.secret_key = os.environ.get('FLASK_SECRET_KEY') or secrets.token_hex(32)

@app.route("/base")
def base():
    return render_template("base.html", title="Base")

@app.route("/")
def home():
    return render_template("home.html", title="Home", cssfile="home")

@app.route("/about")
def about():
    return render_template("about.html", title="About Us", cssfile="about")

@app.route("/friends")
def friends():
    if 'editing' in session and not request.args.get('keep_editing'):
        session.pop('editing', None)
    return render_template(
        "friends.html",
        title="Friends",
        cssfile="friends",
        contacts=friendsbook.contact.contact_list(),
        editing=session.get('editing', False),
        current_contact_id=session.get('editing_contact', None)
    )

@app.route("/family")
def family():
    return render_template(
        "family.html",
        title="Family",
        cssfile="family",
        contacts=friendsbook.contact.contact_list(),
    )

@app.route("/add_contact", methods=['POST'])
def add_contact():
    try:
        print(friendsbook.contact.contact_list())
        fullname = request.form['fullname'].strip()
        if not fullname:
            raise ValueError("Full name is required")
            
        friendsbook.contact.add_contact(
            fullname=fullname,
            age=int(request.form.get('age', 0)),
            gender=request.form['gender'].strip(),
            kinship=request.form.get('kinship', 'none').strip()
        )
    except (KeyError, ValueError) as e:
        app.logger.error(f"Error adding contact: {str(e)}")
    finally:
        return redirect(url_for('friends'))

@app.route("/edit_contact", methods=["POST"])
def edit_contact():
    print(friendsbook.contact.contact_list())
    session['editing'] = True
    session['editing_contact'] = request.form.get('contact_id')
    return redirect(url_for('friends', keep_editing=True))

@app.route("/cancel_edit")
def cancel_edit():
    session.pop('editing', None)
    session.pop('editing_contact', None)
    return redirect(url_for('friends'))

@app.route("/del_contact", methods=['POST'])
def del_contact():
    try:
        friendsbook.contact.del_contact(
            request.form['contact_id']
        )
    except KeyError:
        app.logger.error("Attempt to delete non-existent contact")
    return redirect(url_for('friends'))

@app.route("/update_contact", methods=["POST"])
def update_contact():
    try:
        fullname = request.form['fullname'].strip()
        gender = request.form['gender'].strip()
        
        if not fullname:
            raise ValueError("Full name is required")
        if not gender:
            raise ValueError("Gender is required")
        
        friendsbook.contact.update_contact(
            contact_id=request.form['current_contact_id'],
            fullname=fullname,
            age=int(request.form.get('age', 0)),
            gender=gender,
            kinship=request.form.get('kinship', 'none').strip()
        )
        
    except KeyError as e:
        app.logger.error(f"Missing form field: {str(e)}")
    except ValueError as e:
        app.logger.error(f"Validation error: {str(e)}")
    except Exception as e:
        app.logger.error(f"Update failed: {str(e)}")
    finally:
        session.pop('editing', None)
        session.pop('editing_contact', None)
        return redirect(url_for('friends'))

@app.route("/groups", methods=['GET', 'POST'])
def groups():
    if request.method == 'POST':
        group_name = request.form['group_name'].strip()
        group_tag = request.form.get('group_tag', '').strip()
        members = request.form.getlist('members')
        
        if group_name:
            friendsbook.group.add_group(
                name=group_name,
                tag=group_tag,
                members=members
            )
    
    return render_template(
        "groups.html",
        title="Groups",
        cssfile="groups",
        contacts=friendsbook.contact.contact_list(),
        groups=friendsbook.group.group_list()
    )

@app.route("/delete_group", methods=['POST'])
def delete_group():
    group_id = request.form['group_id']
    friendsbook.group.del_group(group_id)
    return redirect(url_for('groups'))



if __name__ == "__main__":
    app.run(debug=True, port=9000)
