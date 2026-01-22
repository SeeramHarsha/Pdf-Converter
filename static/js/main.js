const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const fileNameDisplay = document.getElementById('file-name-display');
const uploadForm = document.getElementById('upload-form');
const submitBtn = document.getElementById('submit-btn');
const loader = document.getElementById('loader');
const resultArea = document.getElementById('result-area');
const outputText = document.getElementById('output-text');
const copyBtn = document.getElementById('copy-btn');
const downloadBtn = document.getElementById('download-btn');

// Drag and drop logic
dropZone.addEventListener('click', () => fileInput.click());

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('dragover');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');
    if (e.dataTransfer.files.length) {
        fileInput.files = e.dataTransfer.files;
        updateFileName();
    }
});

fileInput.addEventListener('change', updateFileName);

function updateFileName() {
    if (fileInput.files.length) {
        fileNameDisplay.textContent = `Selected: ${fileInput.files[0].name}`;
        fileNameDisplay.style.color = "#4F46E5";
    }
}

// Form Submission
uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    if (!fileInput.files.length) {
        alert("Please select a file first.");
        return;
    }

    const formData = new FormData(uploadForm);

    // UI Updates
    submitBtn.disabled = true;
    loader.style.display = 'block';
    resultArea.style.display = 'none';

    try {
        const response = await fetch('/ocr', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            outputText.value = data.text;
            resultArea.style.display = 'block';
            // Scroll to result
            resultArea.scrollIntoView({ behavior: 'smooth' });
        } else {
            alert("Error: " + (data.error || "Failed to process document."));
        }
    } catch (error) {
        alert("An error occurred: " + error.message);
    } finally {
        submitBtn.disabled = false;
        loader.style.display = 'none';
    }
});

// Copy to clipboard
copyBtn.addEventListener('click', () => {
    outputText.select();
    document.execCommand('copy');
    copyBtn.textContent = 'Copied!';
    setTimeout(() => {
        copyBtn.textContent = 'Copy Text';
    }, 2000);
});

// Download as .txt
downloadBtn.addEventListener('click', () => {
    const text = outputText.value;
    const blob = new Blob([text], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'extracted_text.txt';
    a.click();
    window.URL.revokeObjectURL(url);
});
