from flask import Flask,render_template,request,redirect,url_for,flash
import sqlite3 as sql
app=Flask(__name__)

@app.route("/")
def index():
    con=sql.connect("db_web.db")
    con.row_factory=sql.Row
    cur=con.cursor()
    cur.execute("select * from Comp")
    data=cur.fetchall()
    a=''
    with open('f.text', 'r') as f:
        a=f.read()
        if a!='':
            a=1
        else:
            a=0
    return render_template("index.html",datas=data, a=a)

@app.route('/promocode')
def prm():
    return render_template('layout.html')

@app.route('/promocode', methods=['POST'])
def prom():
    if request.method=='POST':
        p=request.form['promocode']
        if p=='A':
            with open('f.text', 'w') as f:
                f.write('A')
    return redirect('/')




@app.route("/add_comp",methods=['POST','GET'])
def add_user():
    if request.method=='POST':
        uname=request.form['uname']
        price=request.form['price']
        SSD=request.form['SSD']
        RAM=request.form['RAM']
        Mother_Curcuit=request.form['Mother_Curcuit']
        Processor=request.form['Processor']
        Videocard=request.form['Videocard']
        con=sql.connect("db_web.db")
        cur=con.cursor()
        cur.execute("select UID from Comp")
        data=cur.fetchall()
        print(data)
        i=0
        if data==[]:
            i=1
        else :
            i=int(data[-1]['UID'])+1
        cur.execute("""insert into Comp(UID,
UNAME,
PRICE,
VIDEOCARD,
PROCCESOR,
MC,
RAM,
SSD) values (?,?, ?,?, ?,?, ?,?)""",(i, uname,
price,
SSD,
RAM,
Mother_Curcuit,
Processor,
Videocard))
        con.commit()
        flash('Comp Added','success')
        return redirect(url_for("index"))
    return render_template("add_user.html")

@app.route("/edit_comp/<string:uid>",methods=['POST','GET'])
def edit_user(uid):
    if request.method=='POST':
        uname=request.form['uname']
        price=request.form['price']
        SSD=request.form['SSD']
        RAM=request.form['RAM']
        Mother_Curcuit=request.form['Mother_Curcuit']
        Processor=request.form['Processor']
        Videocard=request.form['Videocard']
        con=sql.connect("db_web.db")
        cur=con.cursor()
        cur.execute("""update Comp set 
                    UNAME=?,
PRICE=?,
VIDEOCARD=?,
PROCCESOR=?,
MC=?,
RAM=?,
SSD=?
                     where UID=?""",(uname,
price,
SSD,
RAM,
Mother_Curcuit,
Processor,
Videocard, uid))
        con.commit()
        flash('Comp Updated','success')
        return redirect(url_for("index"))
    con=sql.connect("db_web.db")
    con.row_factory=sql.Row
    cur=con.cursor()
    cur.execute("select * from Comp where UID=?",(uid,))
    data=cur.fetchone()
    return render_template("edit_user.html",datas=data)
    
@app.route("/delete_user/<string:uid>",methods=['GET'])
def delete_user(uid):
    con=sql.connect("db_web.db")
    cur=con.cursor()
    cur.execute("delete from Comp where UID=?",(uid,))
    con.commit()
    flash('Comp Deleted','warning')
    return redirect(url_for("index"))
    
if __name__=='__main__':
    app.secret_key='admin123'
    app.run(debug=True)