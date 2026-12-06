import streamlit as st
import sqlite3, urllib.parse, time, random
from datetime import datetime
from fpdf import FPDF
st.set_page_config(page_title="FutureSecure", page_icon="🌿", layout="wide")

# ============ LANGUAGE - HAR LANGUAGE APNI ASLI ME ============
LANGS = {
"English": {"welcome":"Welcome Back","create":"Create Account","new_user":"New here? Create account in 1 minute","back_msg":"Back again? Login","name":"Full Name","email":"Email Address","pass":"Password","create_btn":"Create Account","login_btn":"Login","already":"Already have account?","new_q":"New here? No account?","login_go":"Go to Login →","create_go":"Create New Account →","hello":"Hello","dashboard":"Dashboard","self":"Self Study","lecture":"Smart Lectures","guess":"AI Guess Paper","ready":"Readiness Score","focus":"Focus Timer","time":"Timetable","notes":"Notes & To-Do","career":"Career","place":"Placement","journal":"Study Journal","pyq":"PYQ Analytics","chat":"Chatbot","interview":"Interview","resume":"Resume + ATS Checker","owner":"Owner Database","pdf":"PDF Library","logout":"Logout","tip":"Tip of the day","notes_h":"My Notes","tasks":"Tasks Done","journal_d":"Journal Days","new_msg":"New here? First create your first note in Notes & To-Do.","menu":"Choose Menu","logged":"Logged in:","write_chapter":"Write chapter first!","save_note":"Save Note","add_task":"Add Task","preview":"Preview","download":"Download","make_pdf":"Make PDF","field":"Field","subject":"Subject","chapter":"Chapter","notes_pdf":"Notes PDF","ques_pdf":"Questions PDF","year_pdf":"Year Paper PDF","gate_pdf":"GATE Paper PDF","save":"Save","next":"Next","check":"Check Answer"},
"Hindi": {"welcome":"वापस स्वागत है","create":"अकाउंट बनाओ","new_user":"नए हो? 1 मिनट में अकाउंट बनाओ","back_msg":"वापस आ गए? लॉगिन करो","name":"पूरा नाम","email":"ईमेल पता","pass":"पासवर्ड","create_btn":"अकाउंट बनाओ","login_btn":"लॉगिन","already":"पहले से अकाउंट है?","new_q":"नए हो? अकाउंट नहीं है?","login_go":"लॉगिन करो →","create_go":"नया अकाउंट बनाओ →","hello":"नमस्ते","dashboard":"डैशबोर्ड","self":"सेल्फ स्टडी","lecture":"स्मार्ट लेक्चर","guess":"AI गेस पेपर","ready":"रेडीनेस स्कोर","focus":"फोकस टाइमर","time":"टाइमटेबल","notes":"नोट्स और टू-डू","career":"करियर","place":"प्लेसमेंट","journal":"स्टडी जर्नल","pyq":"PYQ एनालिटिक्स","chat":"चैटबॉट","interview":"इंटरव्यू","resume":"रिज्यूमे + ATS चेकर","owner":"ओनर डेटाबेस","pdf":"PDF लाइब्रेरी","logout":"लॉगआउट","tip":"आज का टिप","notes_h":"मेरे नोट्स","tasks":"पूरे हुए काम","journal_d":"जर्नल दिन","new_msg":"नए हो? पहले नोट्स और टू-डू में जाकर अपना पहला नोट बनाओ।","menu":"मेनू चुनो","logged":"लॉगिन है:","write_chapter":"पहले चैप्टर लिखो!","save_note":"नोट सेव करो","add_task":"टास्क जोड़ो","preview":"प्रीव्यू","download":"डाउनलोड","make_pdf":"PDF बनाओ","field":"फील्ड","subject":"विषय","chapter":"चैप्टर","notes_pdf":"नोट्स PDF","ques_pdf":"प्रश्न PDF","year_pdf":"ईयर पेपर PDF","gate_pdf":"GATE पेपर PDF","save":"सेव करो","next":"आगे","check":"उत्तर चेक करो"},
"Hinglish": {"welcome":"Welcome Back","create":"Create Account","new_user":"Naye ho? Bas 1 minute me account banao","back_msg":"Wapas aa gaye? Login karo","name":"Full Name","email":"Email Address","pass":"Password","create_btn":"Create Account","login_btn":"Login","already":"Already have account?","new_q":"Naye ho? Account nahi hai?","login_go":"Login Karo →","create_go":"Create New Account →","hello":"Namaste","dashboard":"Dashboard","self":"Self Study","lecture":"Smart Lectures","guess":"AI Guess Paper","ready":"Readiness Score","focus":"Focus Timer","time":"Timetable","notes":"Notes & To-Do","career":"Career","place":"Placement","journal":"Study Journal","pyq":"PYQ Analytics","chat":"Chatbot","interview":"Interview","resume":"Resume + ATS Checker","owner":"Owner Database","pdf":"PDF Library","logout":"Logout","tip":"Aaj ka Tip","notes_h":"My Notes","tasks":"Tasks Done","journal_d":"Journal Days","new_msg":"Naye ho? Pehle Notes & To-Do me jaake apna pehla Note banao.","menu":"Menu Chuno","logged":"Logged in:","write_chapter":"Pehle chapter likh!","save_note":"Note Save Karo","add_task":"Task Add Karo","preview":"Preview","download":"Download","make_pdf":"PDF Banao","field":"Field","subject":"Subject","chapter":"Chapter","notes_pdf":"Notes PDF","ques_pdf":"Questions PDF","year_pdf":"Year Paper PDF","gate_pdf":"GATE Paper PDF","save":"Save","next":"Next","check":"Answer Check Karo"},
"Bengali": {"welcome":"আবার স্বাগতম","create":"অ্যাকাউন্ট তৈরি করুন","new_user":"নতুন? 1 মিনিটে অ্যাকাউন্ট তৈরি করুন","back_msg":"আবার এসেছেন? লগইন করুন","name":"পুরো নাম","email":"ইমেইল ঠিকানা","pass":"পাসওয়ার্ড","create_btn":"অ্যাকাউন্ট তৈরি করুন","login_btn":"লগইন","already":"আগে থেকে অ্যাকাউন্ট আছে?","new_q":"নতুন? অ্যাকাউন্ট নেই?","login_go":"লগইন করুন →","create_go":"নতুন অ্যাকাউন্ট তৈরি করুন →","hello":"নমস্কার","dashboard":"ড্যাশবোর্ড","self":"সেলফ স্টাডি","lecture":"স্মার্ট লেকচার","guess":"AI গেস পেপার","ready":"রেডিনেস স্কোর","focus":"ফোকাস টাইমার","time":"টাইমটেবিল","notes":"নোটস ও টু-ডু","career":"ক্যারিয়ার","place":"প্লেসমেন্ট","journal":"স্টাডি জার্নাল","pyq":"PYQ অ্যানালিটিক্স","chat":"চ্যাটবট","interview":"ইন্টারভিউ","resume":"রিজিউমে + ATS চেকার","owner":"ওনার ডাটাবেস","pdf":"PDF লাইব্রেরি","logout":"লগআউট","tip":"আজকের টিপ","notes_h":"আমার নোটস","tasks":"শেষ হওয়া কাজ","journal_d":"জার্নাল দিন","new_msg":"নতুন? প্রথমে নোটস ও টু-ডু-তে গিয়ে আপনার প্রথম নোট তৈরি করুন।","menu":"মেনু বাছুন","logged":"লগইন আছে:","write_chapter":"প্রথমে চ্যাপ্টার লিখুন!","save_note":"নোট সেভ করুন","add_task":"টাস্ক যোগ করুন","preview":"প্রিভিউ","download":"ডাউনলোড","make_pdf":"PDF তৈরি করুন","field":"ফিল্ড","subject":"বিষয়","chapter":"অধ্যায়","notes_pdf":"নোটস PDF","ques_pdf":"প্রশ্ন PDF","year_pdf":"বছরের পেপার PDF","gate_pdf":"GATE পেপার PDF","save":"সেভ করুন","next":"পরের","check":"উত্তর চেক করুন"},
"Tamil": {"welcome":"மீண்டும் வருக","create":"கணக்கை உருவாக்கு","new_user":"புதியவரா? 1 நிமிடத்தில் கணக்கை உருவாக்கு","back_msg":"மீண்டும் வந்துவிட்டாய்? உள்நுழை","name":"முழு பெயர்","email":"மின்னஞ்சல் முகவரி","pass":"கடவுச்சொல்","create_btn":"கணக்கை உருவாக்கு","login_btn":"உள்நுழை","already":"ஏற்கனவே கணக்கு உள்ளதா?","new_q":"புதியவரா? கணக்கு இல்லையா?","login_go":"உள்நுழை →","create_go":"புதிய கணக்கை உருவாக்கு →","hello":"வணக்கம்","dashboard":"டாஷ்போர்டு","self":"சுய படிப்பு","lecture":"ஸ்மார்ட் விரிவுரை","guess":"AI யூகத் தாள்","ready":"தயார்நிலை மதிப்பெண்","focus":"கவனம் டைமர்","time":"அட்டவணை","notes":"குறிப்புகள் மற்றும் செய்ய வேண்டியவை","career":"தொழில்","place":"வேலைவாய்ப்பு","journal":"படிப்பு நாட்குறிப்பு","pyq":"PYQ பகுப்பாய்வு","chat":"சாட்பாட்","interview":"நேர்காணல்","resume":"ரெஸ்யூம் + ATS சரிபார்ப்பு","owner":"உரிமையாளர் தரவுத்தளம்","pdf":"PDF நூலகம்","logout":"வெளியேறு","tip":"இன்றைய குறிப்பு","notes_h":"என் குறிப்புகள்","tasks":"முடிந்த வேலைகள்","journal_d":"நாட்குறிப்பு நாட்கள்","new_msg":"புதியவரா? முதலில் குறிப்புகள் பகுதிக்கு சென்று உங்கள் முதல் குறிப்பை உருவாக்கவும்.","menu":"மெனுவை தேர்வு செய்","logged":"உள்நுழைந்துள்ளது:","write_chapter":"முதலில் அத்தியாயத்தை எழுதவும்!","save_note":"குறிப்பை சேமி","add_task":"பணியை சேர்","preview":"முன்னோட்டம்","download":"பதிவிறக்கம்","make_pdf":"PDF உருவாக்கு","field":"துறை","subject":"பாடம்","chapter":"அத்தியாயம்","notes_pdf":"குறிப்புகள் PDF","ques_pdf":"கேள்விகள் PDF","year_pdf":"ஆண்டு தாள் PDF","gate_pdf":"GATE தாள் PDF","save":"சேமி","next":"அடுத்து","check":"பதிலை சரிபார்"},
"Telugu": {"welcome":"మళ్ళీ స్వాగతం","create":"ఖాతా సృష్టించండి","new_user":"కొత్తవారా? 1 నిమిషంలో ఖాతా సృష్టించండి","back_msg":"మళ్ళీ వచ్చారా? లాగిన్ చేయండి","name":"పూర్తి పేరు","email":"ఇమెయిల్ చిరునామా","pass":"పాస్‌వర్డ్","create_btn":"ఖాతా సృష్టించండి","login_btn":"లాగిన్","already":"ఇప్పటికే ఖాతా ఉందా?","new_q":"కొత్తవారా? ఖాతా లేదా?","login_go":"లాగిన్ చేయండి →","create_go":"కొత్త ఖాతా సృష్టించండి →","hello":"నమస్తే","dashboard":"డాష్‌బోర్డ్","self":"స్వీయ అధ్యయనం","lecture":"స్మార్ట్ ఉపన్యాసాలు","guess":"AI ఊహా పేపర్","ready":"సంసిద్ధత స్కోర్","focus":"ఫోకస్ టైమర్","time":"టైమ్‌టేబుల్","notes":"నోట్స్ & టు-డూ","career":"కెరీర్","place":"ప్లేస్‌మెంట్","journal":"స్టడీ జర్నల్","pyq":"PYQ విశ్లేషణ","chat":"చాట్‌బాట్","interview":"ఇంటర్వ్యూ","resume":"రెజ్యూమ్ + ATS చెకర్","owner":"యజమాని డేటాబేస్","pdf":"PDF లైబ్రరీ","logout":"లాగ్‌అవుట్","tip":"ఈ రోజు చిట్కా","notes_h":"నా నోట్స్","tasks":"పూర్తయిన పనులు","journal_d":"జర్నల్ రోజులు","new_msg":"కొత్తవారా? ముందు నోట్స్ లోకి వెళ్లి మీ మొదటి నోట్ సృష్టించండి.","menu":"మెనూ ఎంచుకోండి","logged":"లాగిన్ అయ్యారు:","write_chapter":"ముందు అధ్యాయం రాయండి!","save_note":"నోట్ సేవ్ చేయండి","add_task":"టాస్క్ జోడించండి","preview":"ప్రివ్యూ","download":"డౌన్‌లోడ్","make_pdf":"PDF సృష్టించండి","field":"ఫీల్డ్","subject":"సబ్జెక్ట్","chapter":"అధ్యాయం","notes_pdf":"నోట్స్ PDF","ques_pdf":"ప్రశ్నలు PDF","year_pdf":"ఇయర్ పేపర్ PDF","gate_pdf":"GATE పేపర్ PDF","save":"సేవ్","next":"తదుపరి","check":"సమాధానం చెక్ చేయండి"},
"Marathi": {"welcome":"परत स्वागत","create":"खाते तयार करा","new_user":"नवीन आहात? 1 मिनिटात खाते तयार करा","back_msg":"परत आलात? लॉगिन करा","name":"पूर्ण नाव","email":"ईमेल पत्ता","pass":"पासवर्ड","create_btn":"खाते तयार करा","login_btn":"लॉगिन","already":"आधीच खाते आहे?","new_q":"नवीन आहात? खाते नाही?","login_go":"लॉगिन करा →","create_go":"नवीन खाते तयार करा →","hello":"नमस्कार","dashboard":"डॅशबोर्ड","self":"स्वयं अध्ययन","lecture":"स्मार्ट लेक्चर","guess":"AI अंदाज पेपर","ready":"तयारी स्कोअर","focus":"फोकस टायमर","time":"टाइमटेबल","notes":"नोट्स आणि टू-डू","career":"करिअर","place":"प्लेसमेंट","journal":"स्टडी जर्नल","pyq":"PYQ विश्लेषण","chat":"चॅटबॉट","interview":"मुलाखत","resume":"रेझ्युमे + ATS चेकर","owner":"मालक डेटाबेस","pdf":"PDF लायब्ररी","logout":"लॉगआउट","tip":"आजची टीप","notes_h":"माझे नोट्स","tasks":"पूर्ण कामे","journal_d":"जर्नल दिवस","new_msg":"नवीन आहात? आधी नोट्स मध्ये जाऊन तुमची पहिली नोट तयार करा.","menu":"मेनू निवडा","logged":"लॉगिन आहे:","write_chapter":"आधी चॅप्टर लिहा!","save_note":"नोट सेव्ह करा","add_task":"टास्क जोडा","preview":"प्रीव्ह्यू","download":"डाउनलोड","make_pdf":"PDF तयार करा","field":"फील्ड","subject":"विषय","chapter":"चॅप्टर","notes_pdf":"नोट्स PDF","ques_pdf":"प्रश्न PDF","year_pdf":"इयर पेपर PDF","gate_pdf":"GATE पेपर PDF","save":"सेव्ह करा","next":"पुढे","check":"उत्तर तपासा"},
"Gujarati": {"welcome":"ફરી સ્વાગત","create":"એકાઉન્ટ બનાવો","new_user":"નવા છો? 1 મિનિટમાં એકાઉન્ટ બનાવો","back_msg":"પાછા આવ્યા? લોગિન કરો","name":"પૂરું નામ","email":"ઈમેલ સરનામું","pass":"પાસવર્ડ","create_btn":"એકાઉન્ટ બનાવો","login_btn":"લોગિન","already":"પહેલેથી એકાઉન્ટ છે?","new_q":"નવા છો? એકાઉન્ટ નથી?","login_go":"લોગિન કરો →","create_go":"નવું એકાઉન્ટ બનાવો →","hello":"નમસ્તે","dashboard":"ડેશબોર્ડ","self":"સેલ્ફ સ્ટડી","lecture":"સ્માર્ટ લેક્ચર","guess":"AI ગેસ પેપર","ready":"તૈયારી સ્કોર","focus":"ફોકસ ટાઈમર","time":"ટાઈમટેબલ","notes":"નોટ્સ અને ટુ-ડૂ","career":"કરિયર","place":"પ્લેસમેન્ટ","journal":"સ્ટડી જર્નલ","pyq":"PYQ એનાલિસિસ","chat":"ચેટબોટ","interview":"ઈન્ટરવ્યુ","resume":"રેઝ્યૂમે + ATS ચેકર","owner":"માલિક ડેટાબેસ","pdf":"PDF લાઈબ્રેરી","logout":"લોગઆઉટ","tip":"આજની ટિપ","notes_h":"મારા નોટ્સ","tasks":"પૂરા કામ","journal_d":"જર્નલ દિવસ","new_msg":"નવા છો? પહેલા નોટ્સ માં જઈને તમારી પહેલી નોટ બનાવો.","menu":"મેનુ પસંદ કરો","logged":"લોગિન છે:","write_chapter":"પહેલા ચેપ્ટર લખો!","save_note":"નોટ સેવ કરો","add_task":"ટાસ્ક ઉમેરો","preview":"પ્રિવ્યૂ","download":"ડાઉનલોડ","make_pdf":"PDF બનાવો","field":"ફીલ્ડ","subject":"વિષય","chapter":"ચેપ્ટર","notes_pdf":"નોટ્સ PDF","ques_pdf":"પ્રશ્નો PDF","year_pdf":"ઈયર પેપર PDF","gate_pdf":"GATE પેપર PDF","save":"સેવ કરો","next":"આગળ","check":"જવાબ તપાસો"},
"Punjabi": {"welcome":"ਫਿਰ ਸਵਾਗਤ","create":"ਅਕਾਊਂਟ ਬਣਾਓ","new_user":"ਨਵੇਂ ਹੋ? 1 ਮਿੰਟ ਵਿੱਚ ਅਕਾਊਂਟ ਬਣਾਓ","back_msg":"ਫਿਰ ਆ ਗਏ? ਲਾਗਇਨ ਕਰੋ","name":"ਪੂਰਾ ਨਾਮ","email":"ਈਮੇਲ ਪਤਾ","pass":"ਪਾਸਵਰਡ","create_btn":"ਅਕਾਊਂਟ ਬਣਾਓ","login_btn":"ਲਾਗਇਨ","already":"ਪਹਿਲਾਂ ਤੋਂ ਅਕਾਊਂਟ ਹੈ?","new_q":"ਨਵੇਂ ਹੋ? ਅਕਾਊਂਟ ਨਹੀਂ?","login_go":"ਲਾਗਇਨ ਕਰੋ →","create_go":"ਨਵਾਂ ਅਕਾਊਂਟ ਬਣਾਓ →","hello":"ਸਤਿ ਸ੍ਰੀ ਅਕਾਲ","dashboard":"ਡੈਸ਼ਬੋਰਡ","self":"ਸੈਲਫ ਸਟੱਡੀ","lecture":"ਸਮਾਰਟ ਲੈਕਚਰ","guess":"AI ਗੈਸ ਪੇਪਰ","ready":"ਤਿਆਰੀ ਸਕੋਰ","focus":"ਫੋਕਸ ਟਾਈਮਰ","time":"ਟਾਈਮਟੇਬਲ","notes":"ਨੋਟਸ ਅਤੇ ਟੂ-ਡੂ","career":"ਕਰੀਅਰ","place":"ਪਲੇਸਮੈਂਟ","journal":"ਸਟੱਡੀ ਜਰਨਲ","pyq":"PYQ ਐਨਾਲਿਟਿਕਸ","chat":"ਚੈਟਬੋਟ","interview":"ਇੰਟਰਵਿਊ","resume":"ਰੈਜ਼ਿਊਮੇ + ATS ਚੈਕਰ","owner":"ਮਾਲਕ ਡੇਟਾਬੇਸ","pdf":"PDF ਲਾਇਬ੍ਰੇਰੀ","logout":"ਲਾਗਆਉਟ","tip":"ਅੱਜ ਦਾ ਟਿਪ","notes_h":"ਮੇਰੇ ਨੋਟਸ","tasks":"ਪੂਰੇ ਕੰਮ","journal_d":"ਜਰਨਲ ਦਿਨ","new_msg":"ਨਵੇਂ ਹੋ? ਪਹਿਲਾਂ ਨੋਟਸ ਵਿੱਚ ਜਾ ਕੇ ਆਪਣਾ ਪਹਿਲਾ ਨੋਟ ਬਣਾਓ.","menu":"ਮੈਨੂ ਚੁਣੋ","logged":"ਲਾਗਇਨ ਹੈ:","write_chapter":"ਪਹਿਲਾਂ ਚੈਪਟਰ ਲਿਖੋ!","save_note":"ਨੋਟ ਸੇਵ ਕਰੋ","add_task":"ਟਾਸਕ ਜੋੜੋ","preview":"ਪ੍ਰੀਵਿਊ","download":"ਡਾਊਨਲੋਡ","make_pdf":"PDF ਬਣਾਓ","field":"ਫੀਲਡ","subject":"ਵਿਸ਼ਾ","chapter":"ਚੈਪਟਰ","notes_pdf":"ਨੋਟਸ PDF","ques_pdf":"ਸਵਾਲ PDF","year_pdf":"ਸਾਲ ਪੇਪਰ PDF","gate_pdf":"GATE ਪੇਪਰ PDF","save":"ਸੇਵ ਕਰੋ","next":"ਅੱਗੇ","check":"ਜਵਾਬ ਚੈੱਕ ਕਰੋ"},
"Kannada": {"welcome":"ಮತ್ತೆ ಸ್ವಾಗತ","create":"ಖಾತೆ ರಚಿಸಿ","new_user":"ಹೊಸಬರಾ? 1 ನಿಮಿಷದಲ್ಲಿ ಖಾತೆ ರಚಿಸಿ","back_msg":"ಮತ್ತೆ ಬಂದರಾ? ಲಾಗಿನ್ ಮಾಡಿ","name":"ಪೂರ್ಣ ಹೆಸರು","email":"ಇಮೇಲ್ ವಿಳಾಸ","pass":"ಪಾಸ್‌ವರ್ಡ್","create_btn":"ಖಾತೆ ರಚಿಸಿ","login_btn":"ಲಾಗಿನ್","already":"ಈಗಾಗಲೇ ಖಾತೆ ಇದೆಯೇ?","new_q":"ಹೊಸಬರಾ? ಖಾತೆ ಇಲ್ಲವೇ?","login_go":"ಲಾಗಿನ್ ಮಾಡಿ →","create_go":"ಹೊಸ ಖಾತೆ ರಚಿಸಿ →","hello":"ನಮಸ್ಕಾರ","dashboard":"ಡ್ಯಾಶ್‌ಬೋರ್ಡ್","self":"ಸ್ವಯಂ ಅಧ್ಯಯನ","lecture":"ಸ್ಮಾರ್ಟ್ ಉಪನ್ಯಾಸ","guess":"AI ಊಹಾ ಪತ್ರಿಕೆ","ready":"ಸಿದ್ಧತೆ ಸ್ಕೋರ್","focus":"ಫೋಕಸ್ ಟೈಮರ್","time":"ವೇಳಾಪಟ್ಟಿ","notes":"ಟಿಪ್ಪಣಿಗಳು ಮತ್ತು ಮಾಡಬೇಕಾದವು","career":"ವೃತ್ತಿ","place":"ಪ್ಲೇಸ್‌ಮೆಂಟ್","journal":"ಅಧ್ಯಯನ ಜರ್ನಲ್","pyq":"PYQ ವಿಶ್ಲೇಷಣೆ","chat":"ಚಾಟ್‌ಬಾಟ್","interview":"ಸಂದರ್ಶನ","resume":"ರೆಸ್ಯೂಮ್ + ATS ಪರಿಶೀಲಕ","owner":"ಮಾಲೀಕ ಡೇಟಾಬೇಸ್","pdf":"PDF ಗ್ರಂಥಾಲಯ","logout":"ಲಾಗ್‌ಔಟ್","tip":"ಇಂದಿನ ಸಲಹೆ","notes_h":"ನನ್ನ ಟಿಪ್ಪಣಿಗಳು","tasks":"ಮುಗಿದ ಕೆಲಸಗಳು","journal_d":"ಜರ್ನಲ್ ದಿನಗಳು","new_msg":"ಹೊಸಬರಾ? ಮೊದಲು ಟಿಪ್ಪಣಿಗಳಿಗೆ ಹೋಗಿ ನಿಮ್ಮ ಮೊದಲ ಟಿಪ್ಪಣಿ ರಚಿಸಿ.","menu":"ಮೆನು ಆಯ್ಕೆಮಾಡಿ","logged":"ಲಾಗಿನ್ ಆಗಿದೆ:","write_chapter":"ಮೊದಲು ಅಧ್ಯಾಯ ಬರೆಯಿರಿ!","save_note":"ಟಿಪ್ಪಣಿ ಉಳಿಸಿ","add_task":"ಕಾರ್ಯ ಸೇರಿಸಿ","preview":"ಮುನ್ನೋಟ","download":"ಡೌನ್‌ಲೋಡ್","make_pdf":"PDF ರಚಿಸಿ","field":"ಕ್ಷೇತ್ರ","subject":"ವಿಷಯ","chapter":"ಅಧ್ಯಾಯ","notes_pdf":"ಟಿಪ್ಪಣಿಗಳು PDF","ques_pdf":"ಪ್ರಶ್ನೆಗಳು PDF","year_pdf":"ವರ್ಷದ ಪತ್ರಿಕೆ PDF","gate_pdf":"GATE ಪತ್ರಿಕೆ PDF","save":"ಉಳಿಸಿ","next":"ಮುಂದೆ","check":"ಉತ್ತರ ಪರಿಶೀಲಿಸಿ"},
"Malayalam": {"welcome":"വീണ്ടും സ്വാഗതം","create":"അക്കൗണ്ട് ഉണ്ടാക്കുക","new_user":"പുതിയതാണോ? 1 മിനിറ്റിൽ അക്കൗണ്ട് ഉണ്ടാക്കുക","back_msg":"വീണ്ടും വന്നോ? ലോഗിൻ ചെയ്യുക","name":"പൂർണ്ണ പേര്","email":"ഇമെയിൽ വിലാസം","pass":"പാസ്‌വേഡ്","create_btn":"അക്കൗണ്ട് ഉണ്ടാക്കുക","login_btn":"ലോഗിൻ","already":"ഇതിനകം അക്കൗണ്ട് ഉണ്ടോ?","new_q":"പുതിയതാണോ? അക്കൗണ്ട് ഇല്ലേ?","login_go":"ലോഗിൻ ചെയ്യുക →","create_go":"പുതിയ അക്കൗണ്ട് ഉണ്ടാക്കുക →","hello":"നമസ്കാരം","dashboard":"ഡാഷ്‌ബോർഡ്","self":"സ്വയം പഠനം","lecture":"സ്മാർട്ട് ലെക്ചർ","guess":"AI ഊഹ പേപ്പർ","ready":"സന്നദ്ധത സ്കോർ","focus":"ഫോക്കസ് ടൈമർ","time":"ടൈംടേബിൾ","notes":"നോട്ട്സ് & ടു-ഡൂ","career":"കരിയർ","place":"പ്ലേസ്മെന്റ്","journal":"സ്റ്റഡി ജേണൽ","pyq":"PYQ അനാലിസിസ്","chat":"ചാറ്റ്ബോട്ട്","interview":"ഇന്റർവ്യൂ","resume":"റെസ്യൂം + ATS ചെക്കർ","owner":"ഉടമ ഡാറ്റാബേസ്","pdf":"PDF ലൈബ്രറി","logout":"ലോഗൗട്ട്","tip":"ഇന്നത്തെ ടിപ്പ്","notes_h":"എന്റെ നോട്ട്സ്","tasks":"തീർന്ന ജോലികൾ","journal_d":"ജേണൽ ദിവസങ്ങൾ","new_msg":"പുതിയതാണോ? ആദ്യം നോട്ട്സിൽ പോയി നിങ്ങളുടെ ആദ്യ നോട്ട് ഉണ്ടാക്കുക.","menu":"മെനു തിരഞ്ഞെടുക്കുക","logged":"ലോഗിൻ ചെയ്തു:","write_chapter":"ആദ്യം അധ്യായം എഴുതുക!","save_note":"നോട്ട് സേവ് ചെയ്യുക","add_task":"ടാസ്ക് ചേർക്കുക","preview":"പ്രിവ്യൂ","download":"ഡൗൺലോഡ്","make_pdf":"PDF ഉണ്ടാക്കുക","field":"ഫീൽഡ്","subject":"വിഷയം","chapter":"അധ്യായം","notes_pdf":"നോട്ട്സ് PDF","ques_pdf":"ചോദ്യങ്ങൾ PDF","year_pdf":"വർഷ പേപ്പർ PDF","gate_pdf":"GATE പേപ്പർ PDF","save":"സേവ് ചെയ്യുക","next":"അടുത്തത്","check":"ഉത്തരം പരിശോധിക്കുക"},
"Odia": {"welcome":"ପୁଣି ସ୍ୱାଗତ","create":"ଆକାଉଣ୍ଟ ବନାନ୍ତୁ","new_user":"ନୂଆ? 1 ମିନିଟରେ ଆକାଉଣ୍ଟ ବନାନ୍ତୁ","back_msg":"ପୁଣି ଆସିଲ? ଲଗଇନ୍ କର","name":"ପୁରା ନାମ","email":"ଇମେଲ୍ ଠିକଣା","pass":"ପାସୱାର୍ଡ","create_btn":"ଆକାଉଣ୍ଟ ବନାନ୍ତୁ","login_btn":"ଲଗଇନ୍","already":"ଆଗରୁ ଆକାଉଣ୍ଟ ଅଛି?","new_q":"ନୂଆ? ଆକାଉଣ୍ଟ ନାହିଁ?","login_go":"ଲଗଇନ୍ କର →","create_go":"ନୂଆ ଆକାଉଣ୍ଟ ବନାନ୍ତୁ →","hello":"ନମସ୍କାର","dashboard":"ଡ୍ୟାସବୋର୍ଡ","self":"ନିଜେ ପଢ଼ା","lecture":"ସ୍ମାର୍ଟ ଲେକଚର","guess":"AI ଅନୁମାନ ପେପର","ready":"ପ୍ରସ୍ତୁତି ସ୍କୋର","focus":"ଫୋକସ୍ ଟାଇମର","time":"ଟାଇମଟେବୁଲ","notes":"ନୋଟ୍ସ ଏବଂ ଟୁ-ଡୁ","career":"କ୍ୟାରିଅର","place":"ପ୍ଲେସମେଣ୍ଟ","journal":"ଷ୍ଟଡି ଜର୍ଣ୍ଣାଲ","pyq":"PYQ ବିଶ୍ଳେଷଣ","chat":"ଚାଟବଟ୍","interview":"ଇଣ୍ଟରଭ୍ୟୁ","resume":"ରେଜ୍ୟୁମ୍ + ATS ଚେକର","owner":"ମାଲିକ ଡାଟାବେସ୍","pdf":"PDF ଲାଇବ୍ରେରୀ","logout":"ଲଗଆଉଟ୍","tip":"ଆଜିର ଟିପ୍","notes_h":"ମୋର ନୋଟ୍ସ","tasks":"ସରିଥିବା କାମ","journal_d":"ଜର୍ଣ୍ଣାଲ ଦିନ","new_msg":"ନୂଆ? ପ୍ରଥମେ ନୋଟ୍ସ କୁ ଯାଇ ତୁମର ପ୍ରଥମ ନୋଟ୍ ବନାଅ.","menu":"ମେନୁ ବାଛ","logged":"ଲଗଇନ୍ ଅଛି:","write_chapter":"ପ୍ରଥମେ ଅଧ୍ୟାୟ ଲେଖ!","save_note":"ନୋଟ୍ ସେଭ୍ କର","add_task":"ଟାସ୍କ ଯୋଡ଼","preview":"ପ୍ରିଭ୍ୟୁ","download":"ଡାଉନଲୋଡ୍","make_pdf":"PDF ବନାଅ","field":"ଫିଲ୍ଡ","subject":"ବିଷୟ","chapter":"ଅଧ୍ୟାୟ","notes_pdf":"ନୋଟ୍ସ PDF","ques_pdf":"ପ୍ରଶ୍ନ PDF","year_pdf":"ବର୍ଷ ପେପର PDF","gate_pdf":"GATE ପେପର PDF","save":"ସେଭ୍ କର","next":"ପରବର୍ତ୍ତୀ","check":"ଉତ୍ତର ଯାଞ୍ଚ କର"},
"Assamese": {"welcome":"আকৌ স্বাগতম","create":"একাউণ্ট বনাওক","new_user":"নতুন? 1 মিনিটত একাউণ্ট বনাওক","back_msg":"আকৌ আহিলা? লগইন কৰা","name":"পূৰা নাম","email":"ইমেইল ঠিকনা","pass":"পাছৱৰ্ড","create_btn":"একাউণ্ট বনাওক","login_btn":"লগইন","already":"আগতে একাউণ্ট আছে?","new_q":"নতুন? একাউণ্ট নাই?","login_go":"লগইন কৰা →","create_go":"নতুন একাউণ্ট বনাওক →","hello":"নমস্কাৰ","dashboard":"ডেশব'ৰ্ড","self":"নিজে পঢ়া","lecture":"স্মাৰ্ট লেকচাৰ","guess":"AI অনুমান পেপাৰ","ready":"প্ৰস্তুতি স্ক'ৰ","focus":"ফ'কাছ টাইমাৰ","time":"টাইমটেবুল","notes":"নোটছ আৰু টু-ডু","career":"কেৰিয়াৰ","place":"প্লেচমেণ্ট","journal":"ষ্টাডী জাৰ্ণেল","pyq":"PYQ বিশ্লেষণ","chat":"চাটবট","interview":"ইণ্টাৰভিউ","resume":"ৰিজিউম + ATS চেকাৰ","owner":"মালিক ডাটাবেছ","pdf":"PDF লাইব্ৰেৰী","logout":"লগআউট","tip":"আজিৰ টিপ","notes_h":"মোৰ নোটছ","tasks":"শেষ কাম","journal_d":"জাৰ্ণেল দিন","new_msg":"নতুন? প্ৰথমে নোটছত গৈ তোমাৰ প্ৰথম নোট বনোৱা.","menu":"মেনু বাছা","logged":"লগইন আছে:","write_chapter":"প্ৰথমে অধ্যায় লিখা!","save_note":"নোট ছেভ কৰা","add_task":"টাস্ক যোগ কৰা","preview":"প্ৰিভিউ","download":"ডাউনলোড","make_pdf":"PDF বনোৱা","field":"ফিল্ড","subject":"বিষয়","chapter":"অধ্যায়","notes_pdf":"নোটছ PDF","ques_pdf":"প্ৰশ্ন PDF","year_pdf":"বছৰ পেপাৰ PDF","gate_pdf":"GATE পেপাৰ PDF","save":"ছেভ কৰা","next":"পিছৰ","check":"উত্তৰ পৰীক্ষা কৰা"},
"Urdu": {"welcome":"دوبارہ خوش آمدید","create":"اکاؤنٹ بنائیں","new_user":"نئے ہو؟ 1 منٹ میں اکاؤنٹ بنائیں","back_msg":"واپس آئے؟ لاگ ان کریں","name":"پورا نام","email":"ای میل پتہ","pass":"پاس ورڈ","create_btn":"اکاؤنٹ بنائیں","login_btn":"لاگ ان","already":"پہلے سے اکاؤنٹ ہے؟","new_q":"نئے ہو؟ اکاؤنٹ نہیں؟","login_go":"لاگ ان کرو →","create_go":"نیا اکاؤنٹ بنائیں →","hello":"السلام علیکم","dashboard":"ڈیش بورڈ","self":"خود مطالعہ","lecture":"سمارٹ لیکچر","guess":"AI گیس پیپر","ready":"تیاری اسکور","focus":"فوکس ٹائمر","time":"ٹائم ٹیبل","notes":"نوٹس اور ٹو-ڈو","career":"کیریئر","place":"پلیسمنٹ","journal":"اسٹڈی جرنل","pyq":"PYQ تجزیہ","chat":"چیٹ بوٹ","interview":"انٹرویو","resume":"ریزیومے + ATS چیکر","owner":"مالک ڈیٹا بیس","pdf":"PDF لائبریری","logout":"لاگ آؤٹ","tip":"آج کا ٹپ","notes_h":"میرے نوٹس","tasks":"مکمل کام","journal_d":"جرنل دن","new_msg":"نئے ہو؟ پہلے نوٹس میں جا کر اپنا پہلا نوٹ بناؤ.","menu":"مینو چنو","logged":"لاگ ان ہے:","write_chapter":"پہلے چیپٹر لکھو!","save_note":"نوٹ محفوظ کرو","add_task":"ٹاسک شامل کرو","preview":"پریویو","download":"ڈاؤن لوڈ","make_pdf":"PDF بناؤ","field":"فیلڈ","subject":"مضمون","chapter":"چیپٹر","notes_pdf":"نوٹس PDF","ques_pdf":"سوالات PDF","year_pdf":"سال پیپر PDF","gate_pdf":"GATE پیپر PDF","save":"محفوظ کرو","next":"اگلا","check":"جواب چیک کرو"},
}
if 'lang' not in st.session_state: st.session_state.lang="Hinglish"
def T(k): return LANGS.get(st.session_state.lang, LANGS["Hinglish"]).get(k,k)

st.markdown("""<style>.stApp{background:linear-gradient(135deg,#e8f5e9 0%,#c8e6c9 30%,#a5d6a7 60%,#81c784 100%);background-attachment:fixed;} .header-box{background:linear-gradient(135deg,#1b5e20 0%,#2e7d32 50%,#43a047 100%);padding:28px;border-radius:20px;text-align:center;color:white;margin-bottom:18px;box-shadow:0 8px 25px rgba(27,94,32,.3);} .header-box h1{color:white!important;margin:0;font-size:38px;} .header-box p{color:#e8f5e9!important;} .main-card{background:white;padding:25px;border-radius:20px;box-shadow:0 8px 30px rgba(46,125,50,.15);border-top:5px solid #2e7d32;} .feature-box{background:#f1f8e9;padding:16px;border-radius:15px;border-left:5px solid #66bb6a;margin-bottom:10px;} .feature-box h4{color:#1b5e20!important;margin:0;} .feature-box p{color:#33691e!important;margin:0;font-size:14px;} .info-card{background:white;padding:18px;border-radius:15px;border:1px solid #c8e6c9;box-shadow:0 4px 12px rgba(0,0,0,.05);} .success-box{background:#e8f5e9;border:1px solid #66bb6a;color:#1b5e20;padding:12px;border-radius:10px;font-weight:600;} .stButton>button{background:linear-gradient(135deg,#2e7d32,#43a047)!important;color:white!important;border:none!important;border-radius:12px!important;padding:10px 18px!important;font-weight:700!important;width:100%;} h1,h2,h3{color:#1b5e20!important;}</style>""", unsafe_allow_html=True)

conn = sqlite3.connect('futuresecure_new.db', check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT UNIQUE, password TEXT, user_class TEXT, language TEXT, exam TEXT, created_at TEXT)''')
c.execute('''CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, title TEXT, content TEXT, created_at TEXT)''')
c.execute('''CREATE TABLE IF NOT EXISTS todos (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, task TEXT, done INTEGER DEFAULT 0)''')
c.execute('''CREATE TABLE IF NOT EXISTS journal (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, date TEXT, text TEXT)''')
conn.commit()
def register_user(name,email,password,user_class,language,exam):
    email=email.strip().lower()
    c.execute("SELECT * FROM users WHERE email=?",(email,))
    if c.fetchone():
        c.execute("UPDATE users SET name=?,password=?,user_class=?,language=?,exam=? WHERE email=?",(name,password,user_class,language,exam,email)); conn.commit(); return True
    c.execute("INSERT INTO users (name,email,password,user_class,language,exam,created_at) VALUES (?,?,?,?,?,?,?)",(name,email,password,user_class,language,exam,str(datetime.now()))); conn.commit(); return True
def login_user(email,password):
    email=email.strip().lower(); c.execute("SELECT * FROM users WHERE email=? AND password=?",(email,password)); return c.fetchone()
if 'logged_in' not in st.session_state:
    st.session_state.logged_in=False; st.session_state.user=None; st.session_state.chat=[]; st.session_state.interview_q=0; st.session_state.interview_score=0; st.session_state.auth_mode="register"
top1,top2=st.columns([3,1])
with top2:
    nl=st.selectbox("🌐 Language", list(LANGS.keys()), index=list(LANGS.keys()).index(st.session_state.lang))
    if nl!=st.session_state.lang: st.session_state.lang=nl; st.rerun()
st.markdown('<div class="header-box"><h1>🌿 FutureSecure</h1><p>Your Smart Career Guidance Platform</p></div>', unsafe_allow_html=True)

if not st.session_state.logged_in:
    col1,col2,col3=st.columns([1,2,1])
    with col2:
        st.markdown('<div class="main-card">', unsafe_allow_html=True)
        if st.session_state.auth_mode=="register":
            st.markdown(f"<h2 style='text-align:center;'>{T('create')} 👋</h2>", unsafe_allow_html=True); st.markdown(f"<p style='text-align:center;color:#558b2f;'>{T('new_user')}</p>", unsafe_allow_html=True)
            rn=st.text_input(T('name')); re_=st.text_input(T('email')); rp=st.text_input(T('pass'), type="password")
            rc=st.selectbox(T('field'),["Class 9","Class 10","Class 11","Class 12","B.Tech - CSE","B.Tech - ECE","B.Tech - ME","B.Tech - CE","B.Tech - EE","BCA / MCA","B.Com","BA","B.Sc","Nursing","Law - LLB","Govt Exam","CA / CS","Diploma / ITI","Other"])
            rl=st.selectbox("Language", list(LANGS.keys())); rx=st.selectbox("Exam",["JEE","NEET","CUET","UPSC","SSC","Board Exam","Other"])
            if st.button(T('create_btn')):
                if not rn or not re_ or not rp: st.error(T('name')+" / "+T('email')+" / "+T('pass'))
                else: register_user(rn,re_,rp,rc,rl,rx); st.session_state.lang=rl; st.session_state.auth_mode="login"; st.rerun()
            st.markdown("---"); st.write(T('already'))
            if st.button(T('login_go')): st.session_state.auth_mode="login"; st.rerun()
        else:
            st.markdown(f"<h2 style='text-align:center;'>{T('welcome')} 👋</h2>", unsafe_allow_html=True); st.markdown(f"<p style='text-align:center;color:#558b2f;'>{T('back_msg')}</p>", unsafe_allow_html=True)
            le=st.text_input(T('email')); lp=st.text_input(T('pass'), type="password")
            st.caption("Owner - admin@futuresecure.com / admin123")
            if st.button(T('login_btn')):
                if not le or not lp: st.error(T('email')+" / "+T('pass'))
                elif le.strip().lower()=="admin@futuresecure.com" and lp=="admin123":
                    st.session_state.logged_in=True; st.session_state.user=("Admin","admin@futuresecure.com","admin"); st.rerun()
                else:
                    u=login_user(le,lp)
                    if u:
                        st.session_state.logged_in=True; st.session_state.user=u
                        try:
                            if u[5] in LANGS: st.session_state.lang=u[5]
                        except: pass
                        st.rerun()
                    else: st.error("Wrong Email / Password")
            st.markdown("---"); st.write(T('new_q'))
            if st.button(T('create_go')): st.session_state.auth_mode="register"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

user=st.session_state.user; user_email=user[2] if len(user)>2 else "user@gmail.com"; user_name=user[1] if len(user)>1 else "User"
st.markdown(f'<div class="main-card"><h2>{T("hello")}, {user_name} 🌿</h2><p style="color:#558b2f;">{T("tip")}</p></div>', unsafe_allow_html=True)
if st.button(f"🚪 {T('logout')}"):
    st.session_state.logged_in=False; st.session_state.user=None; st.session_state.auth_mode="login"; st.rerun()
menu_map={"🏠 "+T('dashboard'):"🏠 Dashboard","📚 "+T('self'):"📚 Self Study","🎥 "+T('lecture'):"🎥 Smart Lectures","📝 "+T('guess'):"📝 AI Guess Paper","📊 "+T('ready'):"📊 Readiness Score","⏱️ "+T('focus'):"⏱️ Focus Timer","🗓️ "+T('time'):"🗓️ Timetable","📒 "+T('notes'):"📒 Notes & To-Do","🎯 "+T('career'):"🎯 Career","💼 "+T('place'):"💼 Placement","📖 "+T('journal'):"📖 Study Journal","📈 "+T('pyq'):"📈 PYQ Analytics","💬 "+T('chat'):"💬 Chatbot","🎤 "+T('interview'):"🎤 Interview","📄 "+T('resume'):"📄 Resume + ATS Checker","📚 "+T('pdf'):"📚 PDF Library"}
if user_email=="admin@futuresecure.com": menu_map["👑 "+T('owner')]="👑 Owner Database"
menu_label=st.sidebar.radio(f"📂 {T('menu')}", list(menu_map.keys())); menu=menu_map[menu_label]
st.sidebar.markdown("---"); st.sidebar.success(f"{T('logged')} {user_email}")
sl=st.sidebar.selectbox("🌐 Language", list(LANGS.keys()), index=list(LANGS.keys()).index(st.session_state.lang))
if sl!=st.session_state.lang: st.session_state.lang=sl; st.rerun()

FIELDS={"Class 9":["Maths","Science","English","Hindi","SST","Computer"],"Class 10":["Maths","Science","English","Hindi","SST","Computer"],"Class 11":["Physics","Chemistry","Maths","Biology","Accounts","Business","Economics","History"],"Class 12":["Physics","Chemistry","Maths","Biology","Accounts","Business","Economics","History","Computer Science"],"B.Tech - CSE":["DSA","DBMS","OS","CN","ML","AI","Web Dev","Java","Python","Compiler Design"],"B.Tech - ECE":["Digital Electronics","Signals","EDC","Communication","VLSI"],"B.Tech - ME":["Thermodynamics","Fluid Mechanics","SOM","Machine Design"],"B.Tech - CE":["Surveying","Concrete","Structural Analysis","Geotech"],"B.Tech - EE":["Electrical Machines","Power Systems","Control System"],"BCA / MCA":["C Programming","Java","Python","DSA","DBMS","Web Dev"],"B.Com / M.Com":["Accounts","Business Law","Economics","Taxation"],"BA / MA":["History","Geography","Political Science","Hindi","English"],"B.Sc":["Physics","Chemistry","Maths","Botany","Zoology"],"Diploma / ITI":["Electrical","Mechanical","Civil","Fitter"],"Nursing / Medical":["Anatomy","Physiology","Pharmacology","Pathology"],"Law - LLB":["Constitution","IPC","Contract Law","Family Law"],"Govt Exam - SSC / UPSC / Railway / Bank":["GK","Maths","Reasoning","English","History","Geography","Polity"],"CA / CS":["Accounts","Law","Taxation","Audit"],"Other":["Kuch Bhi"]}
ALL_FIELDS={"Class 9":["Maths","Science","English","Hindi","SST","Computer"],"Class 10":["Maths","Science","English","Hindi","SST","Computer","Sanskrit"],"Class 11":["Physics","Chemistry","Maths","Biology","Accounts","Business","Economics","History","Geography","Political Science"],"Class 12":["Physics","Chemistry","Maths","Biology","Accounts","Business","Economics","History","Geography","Political Science","Computer Science"],"B.Tech - CSE":["DSA","DBMS","OS","CN","ML","AI","Web Dev","Java","Python","Compiler Design"],"B.Tech - ECE":["Digital Electronics","Signals","EDC","Communication","VLSI","Embedded"],"B.Tech - ME":["Thermodynamics","Fluid Mechanics","SOM","Machine Design","Manufacturing"],"B.Tech - CE":["Surveying","Concrete","Structural Analysis","Geotech","Transportation"],"B.Tech - EE":["Electrical Machines","Power Systems","Control System","Power Electronics"],"BCA / MCA":["C Programming","Java","Python","DSA","DBMS","Web Dev"],"B.Com / M.Com":["Accounts","Business Law","Economics","Taxation","Auditing"],"BA / MA":["History","Geography","Political Science","Hindi","English","Sociology"],"B.Sc":["Physics","Chemistry","Maths","Botany","Zoology"],"Diploma / ITI":["Electrical","Mechanical","Civil","Fitter"],"Nursing / Medical":["Anatomy","Physiology","Pharmacology","Pathology"],"Law - LLB":["Constitution","IPC","Contract Law","Family Law","Evidence Act"],"Govt Exam - SSC / UPSC / Railway / Bank":["GK","Maths","Reasoning","English","History","Geography","Polity","Economy","Current Affairs"],"CA / CS":["Accounts","Law","Taxation","Audit","Costing"],"JEE / NEET / CUET":["Physics","Chemistry","Maths","Biology","English","GK"]}
def clean(t): return t.encode("ascii","ignore").decode("ascii")
def get_notes(field,subject,chapter):
    if st.session_state.lang=="English":
        return f"{subject} - {chapter}\n1. Definition: What is {chapter}? Write in your own words.\n2. Important Formula: Remember 3 formulas.\n3. Example: Solve Example 1 and 2.\n4. PYQ: 3-4 questions every year.\n5. Revision: Today - Tomorrow 10 min - Before exam again."
    return f"{subject} - {chapter}\n1. Definition: {chapter} kya hai?\n2. Important Formula: 3 formula yaad karo.\n3. Example: Example 1,2 solve karo.\n4. PYQ: Har saal 3-4 questions.\n5. Revision: Aaj - Kal 10 min - Exam se pehle fir se."
def get_imp_q(subject,chapter):
    return [f"Q{i}. {chapter} - Question {i}" for i in range(1,11)]
def make_pdf(title, lines):
    pdf=FPDF(); pdf.set_auto_page_break(auto=True,margin=20); pdf.add_page(); pdf.set_font("Helvetica","B",16); pdf.cell(0,10,clean(title),new_x="LMARGIN",new_y="NEXT",align="C"); pdf.set_font("Helvetica","",11)
    for l in lines: pdf.multi_cell(0,7,clean(l)); pdf.ln(1)
    return bytes(pdf.output())
def field_notes_lines(field,subject,chapter): return [f"{subject} - {chapter} | {field}", "", f"1. Definition: {chapter}", f"2. Important Points: 5 points", f"3. Formula / Diagram: 3 important", f"4. Example: Example 1,2 solve", f"5. PYQ: Every year 3-4 questions", f"6. Revision: Today - Tomorrow - Before Exam"]
def field_questions_lines(field,subject,chapter,count=20):
    qs=[f"{subject} - {chapter} - Top {count} Questions",""]
    for i in range(1,count+1): qs.append(f"Q{i}. {chapter} Question {i} - 5 marks")
    return qs

if menu=="🏠 Dashboard":
    st.header(f"🏠 {T('dashboard')}")
    c.execute("SELECT COUNT(*) FROM notes WHERE email=?", (user_email,)); total_notes=c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM todos WHERE email=?", (user_email,)); total_tasks=c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM todos WHERE email=? AND done=1", (user_email,)); done_tasks=c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM journal WHERE email=?", (user_email,)); total_journal=c.fetchone()[0]
    readiness=0
    if total_notes+total_tasks>0: readiness=min(100,(done_tasks*20+total_notes*10+total_journal*10))
    c1,c2,c3,c4=st.columns(4)
    with c1: st.markdown(f'<div class="info-card"><h3>📝 {T("notes_h")}</h3><h1 style="color:#2e7d32;">{total_notes}</h1></div>', unsafe_allow_html=True)
    with c2: st.markdown(f'<div class="info-card"><h3>📊 {T("ready")}</h3><h1 style="color:#2e7d32;">{readiness}%</h1></div>', unsafe_allow_html=True)
    with c3: st.markdown(f'<div class="info-card"><h3>✅ {T("tasks")}</h3><h1 style="color:#2e7d32;">{done_tasks}/{total_tasks}</h1></div>', unsafe_allow_html=True)
    with c4: st.markdown(f'<div class="info-card"><h3>📖 {T("journal_d")}</h3><h1 style="color:#2e7d32;">{total_journal}</h1></div>', unsafe_allow_html=True)
    st.progress(readiness/100)
    if total_notes==0 and total_tasks==0: st.info(T('new_msg'))
elif menu=="📚 Self Study":
    st.header(f"📚 {T('self')}")
    f=st.selectbox(T('field'), list(FIELDS.keys())); s=st.selectbox(T('subject'), FIELDS[f]); ch=st.text_input(T('chapter'))
    if st.button(T('make_pdf')):
        if not ch: st.warning(T('write_chapter'))
        else: st.text_area(T('preview'), get_notes(f,s,ch), height=280); [st.write(f"✅ {q}") for q in get_imp_q(s,ch)]
elif menu=="🎥 Smart Lectures":
    st.header(f"🎥 {T('lecture')}")
    f=st.selectbox(T('field'), list(FIELDS.keys())); s=st.selectbox(T('subject'), FIELDS[f]); ch=st.text_input(T('chapter'))
    if st.button(T('make_pdf'), key="lec"):
        if not ch: st.warning(T('write_chapter'))
        else:
            url=f"https://www.youtube.com/results?search_query={urllib.parse.quote(f'{s} {ch} lecture')}"
            st.markdown(f"[▶️ Video]({url})"); st.text_area(T('preview'), get_notes(f,s,ch), height=200)
            st.download_button(T('download'), data=make_pdf(f"{s} {ch}", [get_notes(f,s,ch)]+get_imp_q(s,ch)), file_name=f"{s}_{ch}.pdf", mime="application/pdf")
elif menu=="📝 AI Guess Paper":
    st.header(f"📝 {T('guess')}")
    f=st.selectbox(T('field'), list(FIELDS.keys())); s=st.selectbox(T('subject'), FIELDS[f]); ch=st.text_input(T('chapter'))
    if st.button(T('make_pdf')):
        st.write("Section A - MCQ"); [st.write(f"{i}. {ch or s} MCQ") for i in range(1,6)]
        st.write("Section B - Short"); [st.write(f"{i}. {ch or s} Short") for i in range(1,6)]
elif menu=="📊 Readiness Score":
    st.header(f"📊 {T('ready')}")
    a=st.slider("Syllabus %",0,100,60); b=st.slider("Revision %",0,100,50); cc=st.slider("Mock %",0,100,70); score=int(a*0.4+b*0.3+cc*0.3); st.metric(T('ready'), f"{score}%"); st.progress(score/100)
elif menu=="⏱️ Focus Timer":
    st.header(f"⏱️ {T('focus')}")
    mins=st.selectbox("Minutes?", [25,50,15,60])
    if st.button("▶️ Start"):
        bar=st.progress(0)
        for i in range(101): time.sleep(0.02); bar.progress(i)
        st.success("Done!"); st.balloons()
elif menu=="🗓️ Timetable":
    st.header(f"🗓️ {T('time')}")
    st.markdown('<div class="info-card"><b>6 AM</b> - Revision<br><b>7 AM</b> - New Chapter<br><b>2 PM</b> - PYQ<br><b>5 PM</b> - Mock Test<br><b>8 PM</b> - Revision</div>', unsafe_allow_html=True)
elif menu=="📒 Notes & To-Do":
    st.header(f"📒 {T('notes')}")
    t1,t2=st.tabs(["📝 Notes","✅ To-Do"])
    with t1:
        nt=st.text_input("Title"); nc=st.text_area("Note")
        if st.button(T('save_note')):
            c.execute("INSERT INTO notes (email,title,content,created_at) VALUES (?,?,?,?)",(user_email,nt,nc,str(datetime.now()))); conn.commit(); st.success("Saved!")
        c.execute("SELECT title,content FROM notes WHERE email=? ORDER BY id DESC",(user_email,))
        for title,content in c.fetchall(): st.markdown(f'<div class="feature-box"><h4>{title}</h4><p>{content}</p></div>', unsafe_allow_html=True)
    with t2:
        task=st.text_input("Task")
        if st.button(T('add_task')):
            c.execute("INSERT INTO todos (email,task) VALUES (?,?)",(user_email,task)); conn.commit(); st.success("Added!")
        c.execute("SELECT id,task,done FROM todos WHERE email=?",(user_email,))
        for tid,task,done in c.fetchall():
            colA,colB=st.columns([4,1])
            with colA: st.write(f"{'✅' if done else '⬜'} {task}")
            with colB:
                if st.button("Done", key=f"todo{tid}"): c.execute("UPDATE todos SET done=1 WHERE id=?",(tid,)); conn.commit(); st.rerun()
elif menu=="🎯 Career":
    st.header(f"🎯 {T('career')}")
    course=st.selectbox("Course", ["B.Tech CSE","B.Tech ECE","B.Tech ME","BCA","B.Com","BA","B.Sc","Nursing","Law","Govt Exam","CA","Class 10","Class 12"])
    st.success("1st Year: Basics -> 2nd Year: Core -> 3rd Year: Project + Internship -> 4th Year: Placement")
elif menu=="💼 Placement":
    st.header(f"💼 {T('place')}")
    cgpa=st.slider("CGPA",5.0,10.0,7.5); skill=st.slider("Skills",0,10,5); proj=st.slider("Projects",0,5,1)
    if st.button(T('check')):
        chance=min(95,int(cgpa*6+skill*3+proj*4)); st.metric(T('place'), f"{chance}%"); st.progress(chance/100)
elif menu=="📖 Study Journal":
    st.header(f"📖 {T('journal')}")
    txt=st.text_area("Today?")
    if st.button(T('save')):
        c.execute("INSERT INTO journal (email,date,text) VALUES (?,?,?)",(user_email,str(datetime.now().date()),txt)); conn.commit(); st.success("Saved!")
    c.execute("SELECT date,text FROM journal WHERE email=? ORDER BY id DESC",(user_email,))
    for d,t in c.fetchall(): st.markdown(f'<div class="feature-box"><h4>{d}</h4><p>{t}</p></div>', unsafe_allow_html=True)
elif menu=="📈 PYQ Analytics":
    st.header(f"📈 {T('pyq')}")
    st.bar_chart({"Chapter 1":85,"Chapter 2":70,"Chapter 3":92,"Chapter 4":60,"Chapter 5":78})
elif menu=="💬 Chatbot":
    st.header(f"💬 {T('chat')}")
    for m in st.session_state.chat: st.write(f"**{m['who']}:** {m['msg']}")
    q=st.text_input("Question?")
    if st.button("Send"):
        if q:
            st.session_state.chat.append({"who":"You","msg":q}); st.session_state.chat.append({"who":"Bot","msg":f"{q} - Study daily, solve PYQ, revise. You can do it!"}); st.rerun()
elif menu=="🎤 Interview":
    st.header(f"🎤 {T('interview')}")
    course=st.selectbox("Course", ["B.Tech CSE","B.Tech ECE","B.Tech ME","Nursing","Law","Govt Exam","B.Com","BA"])
    Q={"B.Tech CSE":["Introduce yourself.","Python vs Java?","What is DSA?","What is Normalization?","Tell about your project."],"B.Tech ECE":["Introduce yourself.","What is Digital Electronics?"],"B.Tech ME":["Introduce yourself.","Thermodynamics laws?"],"Nursing":["Introduce yourself.","How to check BP?"],"Law":["Introduce yourself.","What is Constitution?"],"Govt Exam":["Introduce yourself.","Capital of India?"],"B.Com":["Introduce yourself.","What is GST?"],"BA":["Introduce yourself.","Tell about Mughal Empire."]}
    qs=Q.get(course, Q["B.Tech CSE"]); idx=st.session_state.interview_q % len(qs)
    st.markdown(f'<div class="success-box">Interviewer: {qs[idx]}</div>', unsafe_allow_html=True)
    ans=st.text_area("Your Answer")
    if st.button(T('check')):
        if ans: sc=min(100,40+len(ans)//2+random.randint(5,20)); st.session_state.interview_score+=sc; st.success(f"Score: {sc}/100")
    if st.button(T('next')): st.session_state.interview_q+=1; st.rerun()
    st.metric("Total Score", st.session_state.interview_score)
elif menu=="📄 Resume + ATS Checker":
    st.header(f"📄 {T('resume')}")
    f=st.file_uploader("Upload Resume PDF", type=["pdf"])
    if f:
        try:
            from PyPDF2 import PdfReader; reader=PdfReader(f); text=" ".join([(p.extract_text() or "") for p in reader.pages])
        except: text=""
        if not text: text="python java project email linkedin"
        tl=text.lower(); kw=["python","java","project","email","linkedin","communication","team","excel","sql","internship"]; found=[k for k in kw if k in tl]; score=min(98,40+len(found)*6); st.metric("ATS Score", f"{score}/100"); st.progress(score/100); st.write("Found:", found)
elif menu=="📚 PDF Library":
    st.header(f"📚 {T('pdf')} - Sari Field")
    t1,t2,t3,t4=st.tabs([f"📄 {T('notes_pdf')}", f"❓ {T('ques_pdf')}", f"📅 {T('year_pdf')}", f"🎓 {T('gate_pdf')}"])
    with t1:
        c1,c2=st.columns(2)
        with c1: nf=st.selectbox(T('field'), list(ALL_FIELDS.keys()), key="n_f")
        with c2: ns=st.selectbox(T('subject'), ALL_FIELDS[nf], key="n_s")
        nch=st.text_input(T('chapter'), key="n_ch")
        if st.button(T('make_pdf'), key="n_btn"):
            if not nch: st.warning(T('write_chapter'))
            else:
                lines=field_notes_lines(nf,ns,nch); st.markdown(f"### {T('preview')} - {ns} - {nch}"); st.markdown(f'<div class="info-card"><p>{"<br>".join(lines)}</p></div>', unsafe_allow_html=True)
                st.download_button(T('download'), data=make_pdf(f"{ns} {nch} Notes", lines), file_name=f"{ns}_{nch}_Notes.pdf", mime="application/pdf")
    with t2:
        c1,c2=st.columns(2)
        with c1: qf=st.selectbox(T('field'), list(ALL_FIELDS.keys()), key="q_f")
        with c2: qs_sub=st.selectbox(T('subject'), ALL_FIELDS[qf], key="q_s")
        qch=st.text_input(T('chapter'), key="q_ch"); qcount=st.selectbox("Count", [20,50,100], key="q_c")
        if st.button(T('make_pdf'), key="q_btn"):
            ch_name=qch if qch else "Full Syllabus"; lines=field_questions_lines(qf,qs_sub,ch_name,int(qcount)); st.markdown(f"### {T('preview')}"); [st.write(f"✅ {x}") for x in lines[:6]]
            st.download_button(T('download'), data=make_pdf(f"{qs_sub} Questions", lines), file_name=f"{qs_sub}_Questions.pdf", mime="application/pdf")
    with t3:
        yf=st.selectbox("Exam", ["JEE Main","NEET","GATE","UPSC","SSC","Railway","Bank","Board Class 10","Board Class 12","CUET","CA Foundation","B.Tech Semester","Nursing","Law"], key="y_f")
        yyear=st.selectbox("Year", ["2025","2024","2023","2022","2021","2020","2019"], key="y_y")
        if st.button(T('make_pdf'), key="y_btn"):
            lines=[f"{yf} Paper {yyear}"]+[f"Q{i}. {yf} {yyear} Question {i}" for i in range(1,51)]
            st.markdown(f"### {T('preview')} - {yf} {yyear}"); st.write(lines[1]); st.write(lines[2])
            st.download_button(T('download'), data=make_pdf(f"{yf} {yyear} Paper", lines), file_name=f"{yf}_{yyear}.pdf", mime="application/pdf")
    with t4:
        gf=st.selectbox("Branch", ["GATE CSE","GATE ECE","GATE ME","GATE CE","GATE EE","GATE IT"], key="g_f"); gy=st.selectbox("Year", ["2025","2024","2023","2022","2021"], key="g_y")
        if st.button(T('make_pdf'), key="g_btn"):
            lines=[f"{gf} Paper {gy}"]+[f"Q{i}. {gf} {gy} Question {i}" for i in range(1,66)]
            st.markdown(f"### {T('preview')} - {gf} {gy}")
            st.download_button(T('download'), data=make_pdf(f"{gf} {gy} Paper", lines), file_name=f"{gf}_{gy}.pdf", mime="application/pdf")
elif menu=="👑 Owner Database":
    if user_email!="admin@futuresecure.com": st.error("Only Owner!")
    else:
        st.header(f"👑 {T('owner')}")
        c.execute("SELECT COUNT(*) FROM users"); st.metric("Total Users", c.fetchone()[0])
        c.execute("SELECT id,name,email,user_class,language,exam,created_at FROM users ORDER BY id DESC")
        for uid,uname,uemail,uclass,ulang,uexam,ucreated in c.fetchall():
            st.markdown(f'<div class="info-card"><b>{uname}</b> - {uemail}<br>Class: {uclass} | Lang: {ulang} | Exam: {uexam}<br>Joined: {ucreated}</div>', unsafe_allow_html=True)
        c.execute("SELECT * FROM users"); all_data="ID, Name, Email, Password, Class, Language, Exam, Date\n"
        for r in c.fetchall(): all_data+=f"{r[0]},{r[1]},{r[2]},{r[3]},{r[4]},{r[5]},{r[6]},{r[7]}\n"
        st.download_button("⬇️ Download Database CSV", data=all_data, file_name="all_users.csv", mime="text/csv")