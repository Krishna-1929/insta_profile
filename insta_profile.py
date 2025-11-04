import tkinter as tk
from tkinter import font as tkfont, PhotoImage, Toplevel
from PIL import Image, ImageTk  # Pillow for handling images

# ------------------ Data ------------------
follower_count = 250
is_following = False

# ------------------ Functions ------------------
def toggle_follow():
    global follower_count, is_following
    if is_following:
        follower_count -= 1
        follow_button.config(text="Follow", bg="#0095f6", fg="white")
        print("Action: User unfollowed.")
        is_following = False
    else:
        follower_count += 1
        follow_button.config(text="Following", bg="#eeeeee", fg="black")
        print("Action: You are now following this user!")
        is_following = True

    followers_label.config(text=f"{follower_count}\nFollowers")


def send_message():
    print("Action: Opening message window...")
    chat_window = Toplevel(root)
    chat_window.title("Messages")
    chat_window.geometry("300x400")
    chat_window.config(bg="white")

    tk.Label(chat_window, text="Chat with Manmay Mishra_074", bg="white", font=bold_font).pack(pady=10)

    chat_box = tk.Text(chat_window, height=15, width=35, state="disabled", bg="#f9f9f9", wrap="word")
    chat_box.pack(padx=10, pady=5)

    msg_entry = tk.Entry(chat_window, width=25)
    msg_entry.pack(side="left", padx=(10, 5), pady=10, fill="x", expand=True)

    def send():
        msg = msg_entry.get()
        if msg.strip():
            chat_box.config(state="normal")
            chat_box.insert("end", f"You: {msg}\n")
            chat_box.config(state="disabled")
            chat_box.see("end")
            msg_entry.delete(0, "end")

    tk.Button(chat_window, text="Send", command=send, bg="#0095f6", fg="white").pack(side="right", padx=(0, 10), pady=10)


def view_story():
    print("Action: Viewing user's story...")
    story_window = Toplevel(root)
    story_window.title("Story")
    story_window.geometry("300x500")
    story_window.config(bg="black")

    story_label = tk.Label(story_window, image=story_img)
    story_label.pack(expand=True, fill="both")

    tk.Button(story_window, text="Close", command=story_window.destroy, bg="white").pack(pady=10)

# ------------------ Main Window ------------------
root = tk.Tk()
root.title("Instagram Profile")
root.geometry("380x600")
root.configure(bg="white")
root.resizable(False, False)

# ------------------ Fonts ------------------
bold_font = tkfont.Font(family="Helvetica", size=12, weight="bold")
regular_font = tkfont.Font(family="Helvetica", size=11)

# ------------------ Header Section ------------------
header_frame = tk.Frame(root, bg="white")
header_frame.pack(pady=20, fill="x", padx=20)
header_frame.columnconfigure(1, weight=1)

# Load profile image (replace with your own image paths)
profile_img_raw = Image.open(r"C:\Users\exam1\Downloads\profile.jpg").resize((80, 80))
profile_img = ImageTk.PhotoImage(profile_img_raw)

story_img_raw = Image.open(r"C:\Users\exam1\Downloads\story.jpg").resize((300, 500))
story_img = ImageTk.PhotoImage(story_img_raw)

pfp_label = tk.Label(header_frame, image=profile_img, bg="white", cursor="hand2")
pfp_label.grid(row=0, column=0, rowspan=2)
pfp_label.bind("<Button-1>", lambda e: view_story())

# ------------------ Stats Section ------------------
stats_frame = tk.Frame(header_frame, bg="white")
stats_frame.grid(row=0, column=1, rowspan=2, sticky="ew", padx=20)
stats_frame.columnconfigure((0, 1, 2), weight=1)

posts_label = tk.Label(stats_frame, text="9\nPosts", font=regular_font, bg="white")
posts_label.grid(row=0, column=0)

followers_label = tk.Label(stats_frame, text=f"{follower_count}\nFollowers", font=regular_font, bg="white")
followers_label.grid(row=0, column=1)

following_label = tk.Label(stats_frame, text="180\nFollowing", font=regular_font, bg="white")
following_label.grid(row=0, column=2)

# ------------------ Info Section ------------------
info_frame = tk.Frame(root, bg="white")
info_frame.pack(fill="x", padx=20, pady=(0, 10))

username_label = tk.Label(info_frame, text="Manmay Mishra_074", font=bold_font, bg="white")
username_label.pack(anchor="w")

bio_label = tk.Label(info_frame, text="AI & Data Science | Loves Coding 💻", font=regular_font, bg="white", justify="left")
bio_label.pack(anchor="w", pady=5)

# ------------------ Buttons ------------------
button_frame = tk.Frame(root, bg="white")
button_frame.pack(fill="x", padx=20, pady=5)
button_frame.columnconfigure((0, 1), weight=1)

follow_button = tk.Button(
    button_frame,
    text="Follow",
    font=bold_font,
    bg="#0095f6",
    fg="white",
    pady=5,
    relief="flat",
    command=toggle_follow
)
follow_button.grid(row=0, column=0, sticky="ew", padx=(0, 5))

message_button = tk.Button(
    button_frame,
    text="Message",
    font=bold_font,
    bg="#eeeeee",
    fg="black",
    pady=5,
    relief="flat",
    command=send_message
)
message_button.grid(row=0, column=1, sticky="ew", padx=(5, 0))

# ------------------ Posts Grid ------------------
posts_frame = tk.Frame(root, bg="#fafafa")
posts_frame.pack(expand=True, fill="both", pady=10)

# Load 9 post images (replace with your own files)
image_files = [
    "post1.jpg", "post2.jpg", "post3.jpg",
    "post4.jpg", "post5.jpg", "post6.jpg",
    "post7.jpg", "post8.jpg", "post9.jpg"
]

post_images = []
for img_path in image_files:
    try:
        img = Image.open(img_path).resize((110, 110))
        post_images.append(ImageTk.PhotoImage(img))
    except Exception as e:
        print(f"Error loading {img_path}: {e}")

index = 0
for i in range(3):
    for j in range(3):
        if index < len(post_images):
            label = tk.Label(posts_frame, image=post_images[index], bg="#fafafa")
            label.grid(row=i, column=j, padx=2, pady=2)
            index += 1
        else:
            placeholder = tk.Frame(posts_frame, bg="gray", width=110, height=110)
            placeholder.grid(row=i, column=j, padx=2, pady=2)

# ------------------ Run ------------------
root.mainloop()
