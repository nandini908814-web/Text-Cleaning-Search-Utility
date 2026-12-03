const $ = (id) => document.getElementById(id);
const source = $("sourceText"), output = $("outputText");
let lastStats = {words:0,characters:0,letters:0,vowels:0,consonants:0,lines:0};

function showStats(stats = {}) {
  $("wordsStat").textContent = stats.words ?? 0;
  $("charsStat").textContent = stats.characters ?? 0;
  $("lettersStat").textContent = stats.letters ?? 0;
  $("vowelsStat").textContent = stats.vowels ?? 0;
  $("consonantsStat").textContent = stats.consonants ?? 0;
  $("linesStat").textContent = stats.lines ?? 0;
  $("outputCount").textContent = `${stats.characters ?? 0} characters`;
}
function countInput() { $("inputCount").textContent = `${source.value.length} characters`; }
async function postJSON(url, data) {
  const response = await fetch(url, {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || "Something went wrong.");
  return result;
}
async function cleanText() {
  try {
    const result = await postJSON("/api/clean", {
      text: source.value,
      case_mode: $("caseMode").value,
      options: {
        remove_blank_lines: $("removeBlank").checked,
        remove_html_tags: $("removeTags").checked,
        remove_emojis: $("removeEmojis").checked,
        remove_urls: $("removeUrls").checked,
        remove_special_chars: $("removeSpecial").checked
      }
    });
    output.value = result.cleaned_text;
    lastStats = result.stats;
    showStats(lastStats);
    $("cleanStatus").textContent = "✓ Text cleaned successfully.";
    $("searchResult").textContent = "Search the cleaned result below.";
  } catch (error) { $("cleanStatus").textContent = error.message; }
}
async function searchText() {
  if (!output.value && source.value) await cleanText();
  try {
    const result = await postJSON("/api/search", {
      text: output.value,
      query: $("searchQuery").value,
      case_sensitive: $("caseSensitive").checked,
      whole_word: $("wholeWord").checked
    });
    $("searchResult").textContent = result.message;
    $("searchResult").style.color = result.found ? "#176b54" : "#b16b46";
  } catch (error) {
    $("searchResult").textContent = error.message;
    $("searchResult").style.color = "#b16b46";
  }
}
$("cleanBtn").addEventListener("click", cleanText);
$("searchBtn").addEventListener("click", searchText);
$("searchQuery").addEventListener("keydown", e => { if (e.key === "Enter") searchText(); });
source.addEventListener("input", countInput);
$("clearBtn").addEventListener("click", () => {
  source.value = ""; output.value = ""; countInput(); showStats();
  $("cleanStatus").textContent = ""; $("searchResult").textContent = "Ready when you are.";
  $("searchQuery").value = "";
});
$("copyBtn").addEventListener("click", async () => {
  if (!output.value) { $("cleanStatus").textContent = "Clean some text first."; return; }
  try { await navigator.clipboard.writeText(output.value); $("cleanStatus").textContent = "✓ Result copied to clipboard."; }
  catch { output.select(); document.execCommand("copy"); $("cleanStatus").textContent = "✓ Result copied."; }
});
source.value = "  Welcome   to   ClearText!  \n\nTHIS is   a sample TEXT.\nUse the cleaner to fix   spaces and line breaks.  ";
countInput();

$("downloadBtn").addEventListener("click", () => {
  if (!output.value) {
    $("cleanStatus").textContent = "Clean some text before downloading.";
    return;
  }
  const blob = new Blob([output.value], {type: "text/plain;charset=utf-8"});
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "cleaned-text.txt";
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
  $("cleanStatus").textContent = "✓ Cleaned text downloaded as cleaned-text.txt.";
});
