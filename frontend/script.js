function send(){
    let msg = document.getElementById("msg").value;
    if(msg==="") return;

    let chatBox = document.getElementById("chatBox");

    chatBox.innerHTML += `<div class="message user">${msg}</div>`;
    document.getElementById("msg").value = "";

    fetch("http://127.0.0.1:5000/chat",{
        method:"POST",
        headers:{ "Content-Type":"application/json" },
        body: JSON.stringify({message: msg})
    })
    .then(res=>res.json())
    .then(data=>{
        chatBox.innerHTML += `<div class="message bot">${data.reply}</div>`;
        chatBox.scrollTop = chatBox.scrollHeight;
    });
}
