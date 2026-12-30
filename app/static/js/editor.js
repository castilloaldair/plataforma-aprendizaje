const initialCode = `<!DOCTYPE html>
<html>
<head>
  <style>
    h1 { color: tomato; }
  </style>
</head>
<body>
  <h1>Hola mundo</h1>
</body>
</html>`;

const textarea = document.getElementById("code-editor");
textarea.value = initialCode;

const editor = CodeMirror.fromTextArea(textarea, {
    mode: "htmlmixed",
    theme: "dracula",
    lineNumbers: true,
    tabSize: 2,
    indentWithTabs: false,
    autoCloseBrackets: false,
});

const preview = document.getElementById("preview");

function updatePreview() {
    preview.srcdoc = editor.getValue();
}

let timer;
editor.on("change", () => {
    clearTimeout(timer);
    timer = setTimeout(updatePreview, 300);
});

updatePreview();