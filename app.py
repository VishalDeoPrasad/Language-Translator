from tkinter import *
from tkinter import ttk
from googletrans import Translator

translator = Translator()

root = Tk()
root.title("Language Translator")
root.geometry("650x500")

header = Label(root, text="Vaagdevi Language Translator",
               font=("Arial", 20, "bold"))
header.pack(pady=10)

Label(root, text="Enter Text:", font=('Arial', 12)).pack()
input_text = Text(root, height=5, width=60)
input_text.pack(pady=5)

languages = {
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "Bengali": "bn",
    "Odia": "or",
    "Urdu": "ur",
    "Sanskrit": "sa",
    "Assamese": "as",
    "Konkani": "gom",
    "Maithili": "mai",
    "Manipuri": "mni",
    "Nepali": "ne",
    "Sindhi": "sd",
    "Dogri": "doi",
    "Kashmiri": "ks",
    "Bodo": "brx",
    "Santali": "sat"
}

Label(root, text="Select Language:", font=('Arial', 12)).pack(pady=5)
combo = ttk.Combobox(root, values=list(languages.keys()), width=70)
combo.pack(pady=10)
combo.set("Select Language")

def translate_text():
    text = input_text.get("1.0", END)
    dest_lang = combo.get()

    lang_code = languages[dest_lang]
    result = translator.translate(text, lang_code)
    output_text.delete("1.0", END)
    output_text.insert(END, result.text)

btn = Button(root, text="Translate", 
             font=('Arial', 14, "bold"),
             bg="green", fg="white",
             command=translate_text)
btn.pack(pady=5)

output_text = Text(root, width=60, height=5)
output_text.pack(pady=10)
root.mainloop()