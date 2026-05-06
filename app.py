import os
from flask import Flask,render_template ,request, session
import uuid
import schedule,time

app = Flask(__name__)
app.secret_key="iouiyutyrdtdftyghujihuytfyghu"

@app.route('/')
def home():
    return render_template("Home.html")

@app.route("/templates")
def design():
    return render_template("design.html")

@app.route("/form/<string:design>",methods=["POST","GET"])
def form(design):
    session["design_session"]=design
    
    return render_template("form.html")

@app.route("/upload",methods=["POST","GET"])
def upload():
    if request.method == "POST":
        firstname = request.form.get("firstname")
        lastname = request.form.get("lastname")
        profession = request.form.get("profession")
        email = request.form.get("email")
        phoneNumber = request.form.get("phoneNumber")
        skills = request.form.get("skills")
        project = request.form.get("project")
        project_desc = request.form.get("project_desc")
        project_link = request.form.get("project_link")
        linkedIn_link = request.form.get("LinkedIn_link")
        github_link = request.form.get("github_Link")
        # Get the uploaded file from the request
        project_image = request.files.get("file")
        Newfilepath=""
    # Make sure the file exists
        if project_image:
        # Define the folder to save the image (ensure the folder exists)
            upload_folder = os.path.join(app.root_path, 'static', 'uploads')
    
        # Ensure the upload folder exists
            if not os.path.exists(upload_folder):
                os.makedirs(upload_folder)

        # Construct the filepath where the image will be saved
            filepath = os.path.join(upload_folder, project_image.filename)
            key = uuid.uuid1()
            Newfilepath = f"{key}{project_image.filename}"
        # Save the uploaded image to the defined filepath
            project_image.save(filepath)
            os.rename(filepath,f"static/uploads/{Newfilepath}")
        
        
    template=session.get("design_session")
    if template == "design_01":
        design_name = "template_01.html"
    elif template == "design_02":
        design_name="template_02.html"
    elif template == "design_03":
        design_name = "template_03.html"    
    else :
        design_name="errorPage.html"        

    return render_template(f"templates_design/{design_name}",firstname=firstname,lastname=lastname,profession = profession,email=email,phoneNumber=phoneNumber,skills=skills,project=project,image=Newfilepath,
    project_desc=project_desc,project_link=project_link,linkedIn_link=linkedIn_link,github_link=github_link)  
  

def delete():
    # Define the directory where the files are stored
    directory = "static/uploads"
    
    # Check if the directory exists
    if os.path.exists(directory):
        files = os.listdir(directory)
        print("Delete function executed")
        
        for f in files:
            file_path = os.path.join(directory, f)
            try:
                # Check if it's a file before trying to delete
                if os.path.isfile(file_path):
                    os.remove(file_path)
                    print(f"Deleted: {file_path}")
                else:
                    print(f"Skipping non-file: {file_path}")
            except Exception as e:
                print(f"Error deleting {file_path}: {e}")
    else:
        print(f"Directory {directory} not found.")

if __name__=="__main__":
    # Schedule the delete function to run daily at 15:56
    schedule.every().day.at("23:50").do(delete)
    app.run(debug=True)

# https://test-url-site.my.canva.site/brown-grey-creative-modern-online-portfolio