let btn = document.getElementById("btn")
// let box = document.getElementById("box")

isChange = true
btn.addEventListener("click" , fun)
function fun(){
    if(isChange){
        para.innerHTML = "This is the Changed text after clicked the button"
        box.style.backgroundColor = "orange"
        isChange =false
    }
    else{
        para.innerHTML = "New Text after change the content" 
        box.style.backgroundColor = "red"
        isChange =true   
    }

}