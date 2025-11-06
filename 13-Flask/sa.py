from flask import Flask,request,jsonify,render_template


app = Flask(__name__)


items = [
    {"id" : 89, "name" : "sarthak", "task" : "writing"},
    {"id" : 90, "name" : "mahesh", "task" : "singing"},
    {"id" : 91, "name" : "suresh", "task" : "dancing"}
]

@app.route("/",methods=["GET","POST"])
def index():
    name = ""
    if request.method == "POST":
        name = request.form.get("name")
    return render_template("welco.html",name = name)

@app.route("/get_items",methods=["GET"])
def get_items():
   return jsonify(items)

@app.route("/get_items/<int:idi>",methods=["GET"])
def search_items(idi):
   i = next((i for i in items if i["id"] == idi),None)
   if i is None:
       return jsonify({"error" : "item not found"}) 
   return jsonify({"Name of the item" : i["name"],"item id" : i["id"]}) 

@app.route("/get_items",methods=["POST"])
def create_items():
   if not request.json or not 'name' in request.json:
      return jsonify({"error":"item not found"})
   new = {
   'id' : items[-1]["id"] + 1 if items else 1,
   'name':request.json["name"],
   'task':request.json["task"]
    }
   items.append(new)
   return jsonify(new)

@app.route("/get_items/<int:idi>",methods = ["PUT"])   
def update_item(idi):
     i = next(i for i in items if i["id"] == idi )
     if i is None:
       jsonify({"error" : "item not found"}) 
     i["name"] = request.json.get('name',i["name"])
     i["task"] = request.json.get('name',i["task"])
     return jsonify(items)

@app.route("/get_items/<int:idi>",methods = ["DELETE"])   
def dele(idi):
     i = next(i for i in items if i["id"] == idi )
     if i is None:
         return jsonify({"error": "Item not found"})
     items.remove(i)
     return jsonify({"item deleted" : i})
    

if __name__== '__main__':
    app.run(debug=True)
