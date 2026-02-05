const resumeTextArea = document.getElementById("resumeText");

pdfjsLib.GlobalWorkerOptions.workerSrc = "lib/pdf.worker.js";

document.getElementById("resumeFile").addEventListener("change", async (e) => {
  const file = e.target.files[0];
  if (!file) return;

  resumeTextArea.value = "Extracting resume text...";

  const reader = new FileReader();
  reader.onload = async function () {
    const typedarray = new Uint8Array(this.result);
    const pdf = await pdfjsLib.getDocument(typedarray).promise;

    let text = "";

    for (let i = 1; i <= pdf.numPages; i++) {
      const page = await pdf.getPage(i);
      const content = await page.getTextContent();
      const strings = content.items.map(item => item.str);
      text += strings.join(" ") + "\n";
    }

    resumeTextArea.value = text;
  };

  reader.readAsArrayBuffer(file);
});

document.getElementById("analyzeBtn").addEventListener("click", () => {
  const resume = resumeTextArea.value;
  const jd = document.getElementById("jdText").value;

  document.getElementById("result").innerText =
    `Resume length: ${resume.length}, JD length: ${jd.length}`;
});
