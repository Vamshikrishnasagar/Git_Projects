import numpy as np
import pandas as pd
import os

# -----------------------------
# Users and products
# -----------------------------
users = ["user1", "user2", "user3"]
products = ["laptop", "mouse", "monitor", "pen drive", "hard disk"]

# Mapping names → IDs
uids = {user: i for i, user in enumerate(users)}
pids = {product: i for i, product in enumerate(products)}

# -----------------------------
# Load or initialize User-Product matrix
# -----------------------------
npy_file = "prd_fq.npy"
csv_file = "prd_fq.csv"

if os.path.exists(npy_file):
    prd_fq = np.load(npy_file)
    print(f"Loaded user-product matrix from {npy_file}")
else:
    prd_fq = np.zeros((len(users), len(products)))
    print("Initialized new user-product matrix")

# -----------------------------
# Save matrix to both npy and csv
# -----------------------------
def save_matrix():
    np.save(npy_file, prd_fq)
    df = pd.DataFrame(prd_fq, index=users, columns=products)
    df.to_csv(csv_file)
    print(f"Saved matrix to {npy_file} and {csv_file}")

# -----------------------------
# Cosine Similarity Function
# -----------------------------
def cosine_similarity(A, B):
    if np.linalg.norm(A) == 0 or np.linalg.norm(B) == 0:
        return 0
    return np.dot(A, B) / (np.linalg.norm(A) * np.linalg.norm(B))

# -----------------------------
# Track product views
# -----------------------------
def viewproduct(uid, pid):
    uid_idx = uids[uid]
    pid_idx = pids[pid]
    prd_fq[uid_idx, pid_idx] += 1
    print("\nUpdated User-Product Matrix:")
    print(prd_fq)
    save_matrix()

# -----------------------------
# Display recommendation list for the user (sorted by frequency)
# -----------------------------
def reclist(uid):
    uid_idx = uids[uid]
    upids = prd_fq[uid_idx]
    plist = np.argsort(upids)[::-1]  # descending sort by freq
    print(f"\nRecommended products for {uid}:")
    for p in plist:
        print(f"{products[p]} (views: {int(upids[p])})")

# -----------------------------
# User-User Recommendation
# -----------------------------
def user_recommend(uid):
    uid_idx = uids[uid]
    target = prd_fq[uid_idx]
    scores = []
    for i in range(len(prd_fq)):
        if i != uid_idx:
            sim = cosine_similarity(target, prd_fq[i])
            scores.append((i, sim))
    scores.sort(key=lambda x: x[1], reverse=True)
    similar_user = scores[0][0]
    print(f"\nMost similar user to {uid}: {users[similar_user]}")
    recommended_products = np.argsort(prd_fq[similar_user])[::-1]
    print(f"Products popular with {users[similar_user]}:")
    for p in recommended_products:
        print(f"{products[p]} (views: {int(prd_fq[similar_user][p])})")

# -----------------------------
# Product-Product Recommendation
# -----------------------------
def product_recommend(pid):
    pid_idx = pids[pid]
    product_matrix = prd_fq.T
    target = product_matrix[pid_idx]
    scores = []
    for i in range(len(product_matrix)):
        if i != pid_idx:
            sim = cosine_similarity(target, product_matrix[i])
            scores.append((i, sim))
    scores.sort(key=lambda x: x[1], reverse=True)
    print(f"\nProducts similar to {products[pid_idx]}:")
    for i in scores:
        print(products[i[0]])

# -----------------------------
# Program Execution
# -----------------------------
if __name__ == "__main__":
    uname = input("Enter user name: ")
    if uname not in uids:
        print("User not found.")
        exit()

    reclist(uname)

    pname = input("\nSelect one product: ")
    if pname not in pids:
        print("Product not found.")
        exit()

    viewproduct(uname, pname)

    user_recommend(uname)

    product_recommend(pname)