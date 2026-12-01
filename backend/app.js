const express = require("express"); 
const cors = require("cors");
const routes = require("./routes/routes")
const inventoryRoutes = require("./routes/inventoryRoutes")
const purchasingRoutes = require("./routes/purchasingRoutes")
const path = require("path"); 
const cookieParser = require("cookie-parser");



const app = express();


app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "views")); 

app.use(cors());
app.use(express.json());
app.use(cookieParser());
app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname,"../frontend/static")));
app.use("/uploads", express.static(path.join(__dirname, "../uploads")));

app.use((req, res, next) => {
  res.locals.currentPath = req.path
  res.locals.user = {id: 1, username: "test_user"};
  next();
})


app.use("/api/auth", routes); 
app.use("/inventory", inventoryRoutes);
app.use("/purchasing", purchasingRoutes);

app.get("/privacy", (req, res)=> {
  res.render("privacy", {title: "privacy policy"});
})

app.get("/signup", (req, res) => {
  res.render("signup", { title: "signup" });
})

app.get("/login", (req, res) => {
  res.render("login", {title: "login"});
})

app.get("/forgotpassword", (req, res) => {
  res.render("forgotpassword", {title: "forgotpassword"});
});

app.get("/dashboard", (req, res) => {
  res.render("dashboard", {title: "dashboard"});
})

module.exports = app;
