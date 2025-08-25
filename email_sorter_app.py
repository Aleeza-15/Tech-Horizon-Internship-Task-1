import streamlit as st

# ---------------------------
# Title
# ---------------------------
st.title("📧 Simple Email Sorter")

# ---------------------------
# Step 1: Input emails
# ---------------------------
st.write("Enter email subjects (one per line):")
user_input = st.text_area("Your Inbox", height=200)

# ---------------------------
# Step 2: Define keyword rules
# ---------------------------
work_keywords = ["meeting", "project", "deadline", "salary", "job", "update", "interview", "appointment", "client"]
spam_keywords = ["win", "free", "lottery", "prize", "claim", "reward", "selected"]
social_keywords = ["friend", "invitation", "dinner", "party", "coffee", "reunion", "comment"]
promotions_keywords = ["offer", "sale", "deal", "discount", "purchase", "travel", "arrivals", "exclusive", "buy one"]
urgent_keywords = ["urgent", "asap", "immediately", "important"]

# ---------------------------
# Step 3: Categorize function
# ---------------------------
def categorize_email(email):
    subject = email.lower()
    if any(word in subject for word in work_keywords):
        return "Work"
    elif any(word in subject for word in spam_keywords):
        return "Spam"
    elif any(word in subject for word in social_keywords):
        return "Social"
    elif any(word in subject for word in promotions_keywords):
        return "Promotions"
    else:
        return "Other"

def check_urgent(email):
    subject = email.lower()
    return any(word in subject for word in urgent_keywords)

# ---------------------------
# Step 4: Run the classifier
# ---------------------------
if st.button("Sort Emails"):
    emails = user_input.split("\n")
    for mail in emails:
        if mail.strip() == "":
            continue
        category = categorize_email(mail)
        urgent_tag = " 🚨URGENT" if check_urgent(mail) else ""
        st.write(f"**{mail}** → {category}{urgent_tag}")



