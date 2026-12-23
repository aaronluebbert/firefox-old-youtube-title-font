// youtube no longer loads its old font on most pages so pull it from google fonts
const link = document.createElement("link")
link.rel = "stylesheet"
link.href = "https://fonts.googleapis.com/css2?family=YouTube+Sans:wght@300..900&display=swap"
document.documentElement.appendChild(link)
