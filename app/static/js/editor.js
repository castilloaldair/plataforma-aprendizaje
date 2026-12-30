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

// Por ahora solo confirmamos que funciona; en el siguiente issue
// usaremos este evento para actualizar la vista previa.
editor.on("change", () => {
    console.log("Código actualizado:", editor.getValue().length, "caracteres");
});