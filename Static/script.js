function predictCareer()
{

var q1 = document.getElementById("q1").value;
var q2 = document.getElementById("q2").value;
var q3 = document.getElementById("q3").value;

var career="";

if(q1=="developer")
career="Software Developer";

else if(q2=="designer")
career="Graphic Designer";

else if(q3=="datascientist")
career="Data Scientist";

localStorage.setItem("career",career);

window.location="result.html";

}