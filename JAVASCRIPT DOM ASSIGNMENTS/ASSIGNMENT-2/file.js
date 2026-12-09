let heading = document.querySelector(".heading")
let click_2 = document.querySelector(".head")
click_2.addEventListener("click",clickFunc)
function clickFunc(){
    heading.style.color = "blue"
    heading.style.fontsize = "40px"
    heading.style.backgroundColor = "pink"
}