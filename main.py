import random
import time

def generate_code(length):
    digits = [str(random.randint(0, 9)) for _ in range(length)]
    return "".join(digits)

def get_clues(secret, guess):
    clues = []
    for i in range(len(secret)):
        if guess[i] == secret[i]:
            clues.append(f"🟢 {guess[i]} (Sahi jagah)")
        elif guess[i] in secret:
            clues.append(f"🟡 {guess[i]} (Galat jagah)")
        else:
            clues.append(f"🔴 {guess[i]} (Maujood nahi)")
    return clues

def use_lifeline(secret):
    total_sum = sum(int(d) for d in secret)
    first_digit_type = "Even (Juft)" if int(secret[0]) % 2 == 0 else "Odd (Taak)"
    print("\n🕵️‍♂️ [HACK CLUE ACTIVATED]")
    print(f"👉 Tamam digits ka majmua (Sum): {total_sum}")
    print(f"👉 Pehla digit '{first_digit_type}' hai.\n")

def play_game():
    print("=" * 45)
    print("🔐 WELCOME TO CODE DETECTIVE: CRACK THE VAULT 🔐")
    print("=" * 45)
    print("Mission: Security alarm bajne se pehle secret password crack karein!\n")

    print("Difficulty Level Chunein:")
    print("1. Easy   (3-Digit Code | 8 Tries)")
    print("2. Medium (4-Digit Code | 7 Tries)")
    print("3. Hard   (5-Digit Code | 6 Tries)")

    choice = input("\nApna option likhein (1, 2, ya 3): ").strip()

    if choice == "1":
        length, max_attempts = 3, 8
    elif choice == "3":
        length, max_attempts = 5, 6
    else:
        length, max_attempts = 4, 7

    secret_code = generate_code(length)
    attempts = 0
    lifeline_used = False

    print(f"\n🔒 Vault Lock ho chuka hai! {length}-digit password guess karein.")
    print("💡 Tip: Ek dafa free hint lene ke liye 'hint' likhein.\n")

    while attempts < max_attempts:
        alert_level = int((attempts / max_attempts) * 100)
        print(f"🚨 Security Alert: {alert_level}% | Baaqi Tries: {max_attempts - attempts}")
        
        guess = input(f"Attempt {attempts + 1} - {length}-digit code darj karein: ").strip().lower()

        if guess == "hint":
            if not lifeline_used:
                use_lifeline(secret_code)
                lifeline_used = True
            else:
                print("⚠️ Aap apna hint pehle hi istemal kar chuke hain!\n")
            continue

        if len(guess) != length or not guess.isdigit():
            print(f"❌ Galat input! Meharbani karke sirf {length} digits (0-9) likhein.\n")
            continue

        attempts += 1

        if guess == secret_code:
            print("\n" + "=" * 45)
            print(f"🔓 VAULT UNLOCKED! Sahi password '{secret_code}' tha!")
            print(f"🎉 Aapne {attempts} attempts mein mission mukammal kiya.")
            
            if attempts <= 2:
                rank = "🏆 Master Cyber Detective"
            elif attempts <= max_attempts - 2:
                rank = "🥈 Senior Investigator"
            else:
                rank = "🥉 Junior Agent"
            print(f"Aapka Rank: {rank}")
            print("=" * 45)
            return

        clues = get_clues(secret_code, guess)
        print("\n🔎 Detective Analysis:")
        for c in clues:
            print("  " + c)
        print("-" * 35)

    print("\n" + "=" * 45)
    print("🚨 ALARM BAJ GAYA! SYSTEM LOCKED! 🚨")
    print(f"Sahi password '{secret_code}' tha. Dobara koshish karein!")
    print("=" * 45)

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nKya aap dobara khelna chahte hain? (y/n): ").strip().lower()
        if again != "y":
            print("👋 Code Detective band ho raha hai. Allah Hafiz!")
            break
