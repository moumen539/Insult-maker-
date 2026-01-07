import random
import os

def generate_killer_tool():
    # الألوان لتجميل واجهة Termux
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    RESET = "\033[0m"

    print(RED + "=" * 60)
    print(f"{YELLOW}      🔥 UNIVERSAL VIOLENCE GENERATOR - CUSTOM EDITION 🔥")
    print(f"{CYAN}              Developed for Professional Roasting")
    print(RED + "=" * 60 + RESET)
    
    # طلب الأسماء من المستخدم
    owner = input(CYAN + "[?] Enter YOUR Name (Owner): " + RESET)
    target = input(YELLOW + "[?] Enter TARGET Name (Victim): " + RESET)
    team = input(CYAN + "[?] Enter your Team/Clan Name (e.g. Brq): " + RESET)
    
    try:
        count = int(input(GREEN + "[?] How many lines to generate?: " + RESET))
        min_words = int(input(GREEN + "[?] Min phrases per line: " + RESET))
        max_words = int(input(GREEN + "[?] Max phrases per line: " + RESET))
    except ValueError:
        print(RED + "[!] Numbers only!" + RESET)
        return

    # القاموس الضخم مع استبدال الأسماء تلقائياً
    words_pool = [
        "كسمك", "كسم شرفك", "العن امك", "يبن القحبه", "العاهره", "يبن الشرموطه", 
        "وربي لاقتل امك", "اليوم انيكك", "طيزك شطه", "بجلخ على كس اختك", 
        "نايم في حضن امك", "وانيكك", "بيفحل كسمك", "اصمل لا انيكك", "يا قحبه", 
        "تخضع لزبي", "افتحك", "افحلك", "نكت اهلك", "اخضعكم", "افحل امكم",
        "يا منيوك", "يا زامل", "يا طرطور", "يا خنيث", "يا محون", "زبي ذهب",
        f"{team} يُٓنٌٓكحََ آُمْٓكَََءء", f"{team} يُنكَحُ أُمَّكَ", "ڜپﺚﻤ", "ﭫﮓ",
        "🔞 كسم شرفك", "🍑 فاتحك 10-0🔥", "🖕🩸 ينزف دم ملون", "⚡🚬 انيكك وتصارخ",
        "😈 زبي بحلقك", "🤯 أطبحك قبل الجحفلة", "👑 انا العم وانت العبد", "🪦 فاتحك انت واهلك",
        "🌈 كسم امك كله الوان", "🥕 تعال مص زبي يا خاضع", "💩 بحشي كسم اسرائيل بطيزك",
        "F*CK YOU", "PIECE OF SH*T", "DICKHEAD", "C*NT", "MOTHERF*CKER", 
        "SUCK MY D*CK", "YOU ARE MY DOG", "SLAVE", "B*TCH", "STFU", "GET RECKED",
        "h̷e̷l̷l̷", "d̷i̷e̷", "f̷u̷c̷k̷", "S̸L̸A̸V̸E̸"
    ]

    custom_phrases = [
        f"يلعن شرف امك {target}", f"ناك كسختك {target}", f"فجر امك {target}",
        f"اغتصب كسختك {target}", f"جلخ عرض امك {target}", f"ناك اختك {target}",
        f"فحل امك {target}", f"شق امك {target}", f"قعر طيز ابوك {target}",
        f"التربية سيس في {target}", f"انيكك يا {target} يا شرموط", f"{target} is a pussy boy",
        f"I own you {target}", f"خضع {target} لعمك {owner}", f"امك بتتناك مني يا {target}",
        f"تسجيل خروج عمك ♕{owner}♕ بعد ما طبح {target}🔥",
        f"تسجيل خروج مرعبك ومخضعك {owner}♕ والضحية {target} خاضع⚡",
        f"يا {target} ڜپﺚﻤ يا منيوك", f"{owner} F*CKED {target}",
        f"يا {target} {team} ينهي شرف عيلتك"
    ]

    file_name = "messages.txt"
    
    with open(file_name, "w", encoding="utf-8") as f:
        for _ in range(count):
            line_len = random.randint(min_words, max_words)
            current_line = []
            
            for _ in range(line_len):
                if random.random() > 0.4:
                    current_line.append(random.choice(words_pool))
                else:
                    current_line.append(random.choice(custom_phrases))

            sentence = " ".join(current_line)
            
            rand_style = random.random()
            if rand_style > 0.8:
                sentence = "# " + sentence
            elif rand_style > 0.6:
                sentence = "**" + sentence + "**"
                
            f.write(sentence + "\n")

    print(GREEN + "=" * 60)
    print(f"[+] DONE! Messages generated for '{target}'")
    print(f"[+] Owner: {owner} | Team: {team}")
    print(f"[+] Saved to: {file_name}")
    print(f"[+] Ready to start the attack! ☠️")
    print("=" * 60 + RESET)

if __name__ == "__main__":
    generate_killer_tool()
