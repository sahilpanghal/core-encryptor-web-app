from cryptography.fernet import Fernet
from flask import Flask, render_template_string, request, jsonify, session
import secrets


class MessageEncryptor:
    def __init__(self, key=None):
        if key:
            self.key = key
        else:
            self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
    
    def get_key(self):
        return self.key
    
    def encrypt_message(self, message):
        if isinstance(message, str):
            message = message.encode()
        encrypted = self.cipher.encrypt(message)
        return encrypted
    
    def decrypt_message(self, encrypted_message):
        decrypted = self.cipher.decrypt(encrypted_message)
        return decrypted.decode()


class ModernButton(tk.Canvas):
    def __init__(self, parent, text, command, theme, **kwargs):
        super().__init__(parent, highlightthickness=0, **kwargs)
        self.command = command
        self.theme = theme
        self.text = text
        self.is_hovered = False
        
        self.configure(bg=theme["card_bg"])
        self.bind("<Button-1>", self._on_click)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        
        self.draw()
    
    def draw(self):
        self.delete("all")
        width = int(self.cget("width"))
        height = int(self.cget("height"))
        
        color = self.theme["button_hover"] if self.is_hovered else self.theme["button_bg"]
        
        # Rounded rectangle
        radius = 10
        self.create_arc(0, 0, radius*2, radius*2, start=90, extent=90, fill=color, outline="")
        self.create_arc(width-radius*2, 0, width, radius*2, start=0, extent=90, fill=color, outline="")
        self.create_arc(0, height-radius*2, radius*2, height, start=180, extent=90, fill=color, outline="")
        self.create_arc(width-radius*2, height-radius*2, width, height, start=270, extent=90, fill=color, outline="")
        self.create_rectangle(radius, 0, width-radius, height, fill=color, outline="")
        self.create_rectangle(0, radius, width, height-radius, fill=color, outline="")
        
        # Text
        self.create_text(width/2, height/2, text=self.text, fill=self.theme["button_fg"], 
                        font=("Helvetica", 11, "bold"))
    
    def _on_click(self, event):
        if self.command:
            self.command()
    
    def _on_enter(self, event):
        self.is_hovered = True
        self.draw()
        self.configure(cursor="hand2")
    
    def _on_leave(self, event):
        self.is_hovered = False
        self.draw()
        self.configure(cursor="")


class EncryptionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 SecureVault - Encryption Tool")
        self.root.geometry("700x800")
        self.root.resizable(False, False)
        
        self.current_theme = "dark"
        self.theme = THEMES[self.current_theme]
        self.encryptor = MessageEncryptor()
        
        self.setup_ui()
        self.apply_theme()
    
    def setup_ui(self):
        # Main container
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        self.header_frame = tk.Frame(self.main_frame, height=80)
        self.header_frame.pack(fill=tk.X, padx=20, pady=(20, 10))
        self.header_frame.pack_propagate(False)
        
        self.title_label = tk.Label(self.header_frame, text="🔐 SecureVault", 
                                   font=("Helvetica", 24, "bold"))
        self.title_label.pack(side=tk.LEFT)
        
        # Theme selector
        self.theme_frame = tk.Frame(self.header_frame)
        self.theme_frame.pack(side=tk.RIGHT)
        
        tk.Label(self.theme_frame, text="Theme:", font=("Helvetica", 10)).pack(side=tk.LEFT, padx=(0, 5))
        self.theme_var = tk.StringVar(value=self.current_theme)
        self.theme_dropdown = ttk.Combobox(self.theme_frame, textvariable=self.theme_var, 
                                          values=list(THEMES.keys()), state="readonly", width=10)
        self.theme_dropdown.pack(side=tk.LEFT)
        self.theme_dropdown.bind("<<ComboboxSelected>>", self.change_theme)
        
        # Key Management Card
        self.key_card = tk.Frame(self.main_frame, relief=tk.FLAT, bd=2)
        self.key_card.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(self.key_card, text="🔑 Encryption Key", 
                font=("Helvetica", 14, "bold")).pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        self.key_entry = tk.Entry(self.key_card, font=("Courier", 10), relief=tk.FLAT, bd=0)
        self.key_entry.pack(fill=tk.X, padx=15, pady=(0, 10), ipady=8)
        self.key_entry.insert(0, self.encryptor.get_key().decode())
        
        key_buttons_frame = tk.Frame(self.key_card)
        key_buttons_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        self.copy_key_btn = ModernButton(key_buttons_frame, "📋 Copy Key", 
                                        self.copy_key, self.theme, width=120, height=35)
        self.copy_key_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.new_key_btn = ModernButton(key_buttons_frame, "🔄 New Key", 
                                       self.generate_new_key, self.theme, width=120, height=35)
        self.new_key_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.load_key_btn = ModernButton(key_buttons_frame, "📥 Load Key", 
                                        self.load_key, self.theme, width=120, height=35)
        self.load_key_btn.pack(side=tk.LEFT)
        
        # Encryption Card
        self.encrypt_card = tk.Frame(self.main_frame, relief=tk.FLAT, bd=2)
        self.encrypt_card.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tk.Label(self.encrypt_card, text="✍️ Message to Encrypt", 
                font=("Helvetica", 14, "bold")).pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        self.encrypt_text = scrolledtext.ScrolledText(self.encrypt_card, height=6, 
                                                      font=("Helvetica", 11), relief=tk.FLAT, bd=0, wrap=tk.WORD)
        self.encrypt_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))
        
        self.encrypt_btn = ModernButton(self.encrypt_card, "🔒 Encrypt Message", 
                                       self.encrypt_message, self.theme, width=150, height=40)
        self.encrypt_btn.pack(pady=(0, 15))
        
        # Decryption Card
        self.decrypt_card = tk.Frame(self.main_frame, relief=tk.FLAT, bd=2)
        self.decrypt_card.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tk.Label(self.decrypt_card, text="🔓 Encrypted Message", 
                font=("Helvetica", 14, "bold")).pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        self.decrypt_text = scrolledtext.ScrolledText(self.decrypt_card, height=6, 
                                                      font=("Courier", 10), relief=tk.FLAT, bd=0, wrap=tk.WORD)
        self.decrypt_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))
        
        self.decrypt_btn = ModernButton(self.decrypt_card, "🔓 Decrypt Message", 
                                       self.decrypt_message, self.theme, width=150, height=40)
        self.decrypt_btn.pack(pady=(0, 15))
        
        # Result Card
        self.result_card = tk.Frame(self.main_frame, relief=tk.FLAT, bd=2)
        self.result_card.pack(fill=tk.BOTH, expand=True, padx=20, pady=(10, 20))
        
        result_header = tk.Frame(self.result_card)
        result_header.pack(fill=tk.X, padx=15, pady=(15, 10))
        
        tk.Label(result_header, text="📄 Result", 
                font=("Helvetica", 14, "bold")).pack(side=tk.LEFT)
        
        self.copy_result_btn = ModernButton(result_header, "📋 Copy", 
                                           self.copy_result, self.theme, width=80, height=30)
        self.copy_result_btn.pack(side=tk.RIGHT)
        
        self.result_text = scrolledtext.ScrolledText(self.result_card, height=5, 
                                                     font=("Helvetica", 11), relief=tk.FLAT, bd=0, 
                                                     wrap=tk.WORD, state=tk.DISABLED)
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
    
    def apply_theme(self):
        self.theme = THEMES[self.current_theme]
        
        # Apply to root and main frames
        self.root.configure(bg=self.theme["bg"])
        self.main_frame.configure(bg=self.theme["bg"])
        self.header_frame.configure(bg=self.theme["bg"])
        self.title_label.configure(bg=self.theme["bg"], fg=self.theme["accent"])
        self.theme_frame.configure(bg=self.theme["bg"])
        
        # Apply to cards
        for card in [self.key_card, self.encrypt_card, self.decrypt_card, self.result_card]:
            card.configure(bg=self.theme["card_bg"])
            for child in card.winfo_children():
                if isinstance(child, tk.Label):
                    child.configure(bg=self.theme["card_bg"], fg=self.theme["fg"])
                elif isinstance(child, tk.Entry):
                    child.configure(bg=self.theme["input_bg"], fg=self.theme["input_fg"], 
                                  insertbackground=self.theme["fg"])
                elif isinstance(child, scrolledtext.ScrolledText):
                    child.configure(bg=self.theme["input_bg"], fg=self.theme["input_fg"], 
                                  insertbackground=self.theme["fg"])
                elif isinstance(child, tk.Frame):
                    child.configure(bg=self.theme["card_bg"])
        
        # Recreate buttons with new theme
        self.recreate_buttons()
    
    def recreate_buttons(self):
        # Key buttons
        for widget in self.key_card.winfo_children():
            if isinstance(widget, tk.Frame):
                key_buttons_frame = widget
                for btn in key_buttons_frame.winfo_children():
                    if isinstance(btn, ModernButton):
                        btn.destroy()
                
                self.copy_key_btn = ModernButton(key_buttons_frame, "📋 Copy Key", 
                                                self.copy_key, self.theme, width=120, height=35)
                self.copy_key_btn.pack(side=tk.LEFT, padx=(0, 10))
                
                self.new_key_btn = ModernButton(key_buttons_frame, "🔄 New Key", 
                                               self.generate_new_key, self.theme, width=120, height=35)
                self.new_key_btn.pack(side=tk.LEFT, padx=(0, 10))
                
                self.load_key_btn = ModernButton(key_buttons_frame, "📥 Load Key", 
                                                self.load_key, self.theme, width=120, height=35)
                self.load_key_btn.pack(side=tk.LEFT)
        
        # Encrypt button
        for widget in self.encrypt_card.winfo_children():
            if isinstance(widget, ModernButton):
                widget.destroy()
        self.encrypt_btn = ModernButton(self.encrypt_card, "🔒 Encrypt Message", 
                                       self.encrypt_message, self.theme, width=150, height=40)
        self.encrypt_btn.pack(pady=(0, 15))
        
        # Decrypt button
        for widget in self.decrypt_card.winfo_children():
            if isinstance(widget, ModernButton):
                widget.destroy()
        self.decrypt_btn = ModernButton(self.decrypt_card, "🔓 Decrypt Message", 
                                       self.decrypt_message, self.theme, width=150, height=40)
        self.decrypt_btn.pack(pady=(0, 15))
        
        # Copy result button
        for widget in self.result_card.winfo_children():
            if isinstance(widget, tk.Frame):
                for btn in widget.winfo_children():
                    if isinstance(btn, ModernButton):
                        btn.destroy()
                        self.copy_result_btn = ModernButton(widget, "📋 Copy", 
                                                           self.copy_result, self.theme, width=80, height=30)
                        self.copy_result_btn.pack(side=tk.RIGHT)
    
    def change_theme(self, event=None):
        self.current_theme = self.theme_var.get()
        self.apply_theme()
    
    def copy_key(self):
        key = self.key_entry.get()
        pyperclip.copy(key)
        messagebox.showinfo("Success", "Key copied to clipboard!")
    
    def generate_new_key(self):
        if messagebox.askyesno("Confirm", "Generate a new key? Previous messages won't be decryptable with the new key."):
            self.encryptor = MessageEncryptor()
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, self.encryptor.get_key().decode())
            messagebox.showinfo("Success", "New key generated!")
    
    def load_key(self):
        key = self.key_entry.get().strip()
        if key:
            try:
                self.encryptor = MessageEncryptor(key=key.encode())
                messagebox.showinfo("Success", "Key loaded successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Invalid key: {str(e)}")
        else:
            messagebox.showwarning("Warning", "Please enter a key first.")
    
    def encrypt_message(self):
        message = self.encrypt_text.get("1.0", tk.END).strip()
        if message:
            try:
                encrypted = self.encryptor.encrypt_message(message)
                self.show_result(encrypted.decode())
            except Exception as e:
                messagebox.showerror("Error", f"Encryption failed: {str(e)}")
        else:
            messagebox.showwarning("Warning", "Please enter a message to encrypt.")
    
    def decrypt_message(self):
        encrypted_message = self.decrypt_text.get("1.0", tk.END).strip()
        if encrypted_message:
            try:
                decrypted = self.encryptor.decrypt_message(encrypted_message.encode())
                self.show_result(decrypted)
            except Exception as e:
                messagebox.showerror("Error", f"Decryption failed: {str(e)}")
        else:
            messagebox.showwarning("Warning", "Please enter an encrypted message to decrypt.")
    
    def show_result(self, text):
        self.result_text.configure(state=tk.NORMAL)
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert("1.0", text)
        self.result_text.configure(state=tk.DISABLED)
    
    def copy_result(self):
        result = self.result_text.get("1.0", tk.END).strip()
        if result:
            pyperclip.copy(result)
            messagebox.showinfo("Success", "Result copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No result to copy.")


def main():
    root = tk.Tk()
    app = EncryptionApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
