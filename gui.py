import tkinter as tk
from tkinter import messagebox
from templates import TEMPLATES
from mailer import send_email

def personalize(name: str, key: str):
    subject, body = TEMPLATES[key]
    return subject, body.format(name=(name.strip() or "there"))

root = tk.Tk()
root.title("Quick Notify")
root.geometry("420x320")

tk.Label(root, text="Enter recipient details and send a pre-drafted email").pack(pady=8)

frm = tk.Frame(root); frm.pack(padx=10, pady=4, fill="x")

tk.Label(frm, text="Name").grid(row=0, column=0, sticky="w")
name_var = tk.StringVar()
tk.Entry(frm, textvariable=name_var, width=36).grid(row=0, column=1, padx=6, pady=2)

tk.Label(frm, text="Email").grid(row=1, column=0, sticky="w")
email_var = tk.StringVar()
tk.Entry(frm, textvariable=email_var, width=36).grid(row=1, column=1, padx=6, pady=2)

tk.Label(frm, text="Template").grid(row=2, column=0, sticky="w")
template_var = tk.StringVar(value=list(TEMPLATES.keys())[0])
tk.OptionMenu(frm, template_var, *TEMPLATES.keys()).grid(row=2, column=1, sticky="w", padx=6, pady=2)

preview = tk.Text(root, height=8, width=50)
preview.pack(padx=10, pady=6)

status = tk.Label(root, text="", fg="blue")
status.pack(pady=2)

def do_preview():
    key = template_var.get()
    subject, body = personalize(name_var.get(), key)
    preview.delete("1.0", "end")
    preview.insert("end", f"Subject: {subject}\n\n{body}")
    status.config(text="Preview ready.", fg="blue")

def do_send():
    email = (email_var.get() or "").strip()
    if "@" not in email:
        messagebox.showerror("Invalid email", "Please enter a valid email address.")
        return
    key = template_var.get()
    subject, body = personalize(name_var.get(), key)
    try:
        send_email(email, subject, body)
        status.config(text=f"Sent to {email}", fg="green")
    except Exception as e:
        status.config(text=f"Send failed: {e}", fg="red")

btns = tk.Frame(root); btns.pack(pady=4)
tk.Button(btns, text="Preview", width=10, command=do_preview).pack(side="left", padx=6)
tk.Button(btns, text="Send",    width=10, command=do_send).pack(side="left", padx=6)

root.mainloop()
