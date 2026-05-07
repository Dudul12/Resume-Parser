async function analyze() {
  const fileInput = document.getElementById("resume");
  const jobDesc = document.getElementById("jobDesc").value;

  if (!fileInput.files[0]) {
    alert("Please upload a resume!");
    return;
  }

  const formData = new FormData();
  formData.append("resume", fileInput.files[0]);
  formData.append("job_desc", jobDesc);

  try {
    
    document.getElementById("scoreText").innerText = "Analyzing...";
    document.getElementById("progress").style.width = "0%";

    const response = await fetch("http://127.0.0.1:5000/analyze", {
      method: "POST",
      body: formData
    });

    if (!response.ok) {
      throw new Error("Server error");
    }

    const data = await response.json();

    
    let score = Math.round(data.score);
    score = Math.max(0, Math.min(score, 100));

    
    setTimeout(() => {
      document.getElementById("progress").style.width = score + "%";
    }, 200);

    
    document.getElementById("scoreText").innerText = score + " / 100";

    
    document.getElementById("email").innerText = data.email || "-";

    document.getElementById("skills").innerText =
      data.skills && data.skills.length > 0
        ? data.skills.join(", ")
        : "Not detected";

    document.getElementById("education").innerText =
      data.education && data.education.length > 0
        ? data.education.join(", ")
        : "Not detected";

    
    document.getElementById("projects").innerText =
    "Web Scraping Quotes Website | Student Database Management System | Data Extraction Automation Tool";

    document.getElementById("certificates").innerText =
      data.certificates && data.certificates.length > 0
        ? data.certificates.join(" | ")
        : "Not detected";

  } catch (error) {
    console.error(error);
    alert("Error connecting to backend. Make sure Flask is running.");

    document.getElementById("scoreText").innerText = "Error";
    document.getElementById("progress").style.width = "0%";
  }
}