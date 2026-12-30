

const textarea = document.getElementById("code-editor");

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