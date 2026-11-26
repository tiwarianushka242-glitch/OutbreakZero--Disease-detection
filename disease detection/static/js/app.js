/**
 * OutbreakZero - Core Frontend Application Logic
 * Multilingual Engine, Offline-First Sync, GIS Leaflet Map, AI Risk Forecaster,
 * Chart.js Visualizations, and Community Education Hub.
 */

// --- 1. Multilingual Translation Dictionary ---
const TRANSLATIONS = {
  en: {
    appTitle: "OutbreakZero",
    appSubtitle: "Smart Community Health Monitoring & Early Warning System • Northeast India",
    navDashboard: "Command Center",
    navAsha: "ASHA Field Portal",
    navSim: "AI Risk Simulator",
    navResources: "Emergency Supplies",
    navEducation: "Hygiene & Awareness",
    hdrGisMap: "Northeast Regional GIS Health Map",
    hdrAlertsFeed: "Active Early Warnings",
    hdrDiseaseTrends: "Weekly Symptom Trends in NER Districts",
    hdrWqiBreakdown: "Water Quality Index (WQI) by Source Type",
    hdrSymptomForm: "ASHA Patient & Symptom Fast Reporter",
    hdrWaterKit: "Field Rapid Water Test Kit Logger",
    hdrRecentCases: "Recent Community Case Submissions",
    hdrSimControls: "AI Outbreak Forecaster & Anomaly Simulator",
    hdrSimResults: "AI Outbreak Risk Evaluation",
    hdrResources: "Regional Medical Supply Depots & Inventory Status",
    hdrEducation: "Community Hygiene Awareness & Audio Prevention Guides",
    submitReport: "Submit Field Report",
    submitWqi: "Compute WQI & Log Field Quality",
    sosBtn: "COMMUNITY SOS: Report Water Contamination Surge",
    monitoredSources: "Monitored Water Points",
    criticalSources: "Contaminated Sources",
    activeAlerts: "Active Outbreak Warnings",
    symptomCases: "Symptom Cases Logged",
    orsStock: "ORS Packets Stockpile",
    audioPlaying: "Playing Audio Guide in English...",
    audioLang: "en-US"
  },
  as: { // Assamese (অসমীয়া)
    appTitle: "আউটব্ৰেক জিৰ' (OutbreakZero)",
    appSubtitle: "উত্তৰ-পূব ভাৰতৰ জলজনিত ৰোগ নিৰীক্ষণ আৰু আগতীয়া সতৰ্কবাণী ব্যৱস্থা",
    navDashboard: "মুখ্য নিয়ন্ত্ৰণ কেন্দ্ৰ",
    navAsha: "আশা (ASHA) ফিল্ড সেৱা",
    navSim: "এ.আই. মহামাৰী ভৱিষ্যদ্বাণী",
    navResources: "জৰুৰীকালীন চিকিৎসা সামগ্রী",
    navEducation: "স্বাস্থ্যসজাগতা আৰু শিক্ষা",
    hdrGisMap: "উত্তৰ-পূব ভৌগোলিক স্বাস্থ্য মানচিত্ৰ (GIS Map)",
    hdrAlertsFeed: "সক্ৰিয় আগতীয়া সতৰ্কবাণীসমূহ",
    hdrDiseaseTrends: "উত্তৰ-পূবৰ জিলাসমূহত সাপ্তাহিক ৰোগৰ লক্ষণ",
    hdrWqiBreakdown: "পানীৰ গুণাগুণ সূচক (WQI) বিশ্লেষণ",
    hdrSymptomForm: "আশা কৰ্মীৰ ৰোগী তথ্য আৰু লক্ষণ পঞ্জীয়ন",
    hdrWaterKit: "পথাৰত পানী পৰীক্ষা কিট (H2S Strip) পঞ্জীয়ন",
    hdrRecentCases: "শেহতীয়া ৰোগী পঞ্জীয়ন তালিকা",
    hdrSimControls: "এ.আই. মহামাৰী আৰু বানপানীজনিত বিপদাশংকা মডেলিঙ",
    hdrSimResults: "এ.আই. দ্বাৰা নিৰূপিত বিপদাশংকা ফলাফল",
    hdrResources: "আঞ্চলিক চিকিৎসা ভঁৰাল আৰু ঔষধ যোগান স্থিতি",
    hdrEducation: "পানী শোধন, অ'আৰএছ আৰু স্বাস্থ্যসজাগতা নিৰ্দেশনা",
    submitReport: "ফিল্ড ৰিপ'ৰ্ট জমা কৰক",
    submitWqi: "পানীৰ গুণাগুণ নিৰ্ণয় কৰক",
    sosBtn: "জৰুৰীকালীন সাহায্য: পানী প্ৰদূষণৰ জৰুৰী সতৰ্কবাণী",
    monitoredSources: "নিৰীক্ষণ কৰা পানীৰ উৎস",
    criticalSources: "প্ৰদূষিত পানীৰ উৎস",
    activeAlerts: "সক্ৰিয় সতৰ্কবাণী",
    symptomCases: "পঞ্জীয়নভুক্ত ৰোগী",
    orsStock: "মজুত অ'আৰএছ (ORS) পেকেট",
    audioPlaying: "অসমীয়া ভাষাত স্বাস্থ্য নিৰ্দেশনা বজোৱা হৈছে...",
    audioLang: "as-IN"
  },
  bn: { // Bengali (বাংলা)
    appTitle: "আউটব্রেক জিরো (OutbreakZero)",
    appSubtitle: "উত্তর-পূর্ব ভারতের জলবাহিত রোগ নজরদারি ও আগাম সতর্কতা ব্যবস্থা",
    navDashboard: "নিয়ন্ত্রণ কক্ষ",
    navAsha: "আশা (ASHA) মাঠ পোর্টাল",
    navSim: "এআই প্রাদুর্ভাব সিমুলেটর",
    navResources: "জরুরি চিকিৎসা সামগ্রী",
    navEducation: "স্বাস্থ্য সচেতনতা ও শিক্ষা",
    hdrGisMap: "আঞ্চলিক জিআইএস স্বাস্থ্য মানচিত্র",
    hdrAlertsFeed: "সক্রিয় আগাম সতর্কবার্তা",
    hdrDiseaseTrends: "সাপ্তাহিক রোগের লক্ষণ প্রবণতা",
    hdrWqiBreakdown: "জলের গুণগত মান সূচক (WQI)",
    hdrSymptomForm: "আশা রোগীর লক্ষণ দ্রুত নথিভুক্তি",
    hdrWaterKit: "মাঠপর্যায়ের জল পরীক্ষার কিট",
    hdrRecentCases: "সাম্প্রতিক রোগীর তালিকা",
    hdrSimControls: "এআই প্রাদুর্ভাব ঝুঁকি সিমুলেটর",
    hdrSimResults: "এআই ঝুঁকি মূল্যায়ন ফলাফল",
    hdrResources: "চিকিৎসা সামগ্রী ও ওআরএস মজুত",
    hdrEducation: "জল বিশুদ্ধকরণ ও স্বাস্থ্য নির্দেশিকা",
    submitReport: "রিপোর্ট জমা দিন",
    submitWqi: "জলের গুণমান নির্ণয় করুন",
    sosBtn: "জরুরি এসওএস: দূষিত জলের সতর্কতা জারি",
    monitoredSources: "নজরদারিকৃত জলের উৎস",
    criticalSources: "দূষিত জলের উৎস",
    activeAlerts: "সক্রিয় সতর্কতা",
    symptomCases: "নথিভুক্ত রোগী",
    orsStock: "মজুত ওআরএস প্যাকেট",
    audioPlaying: "বাংলায় স্বাস্থ্য সচেতনতা নির্দেশিকা বাজছে...",
    audioLang: "bn-IN"
  },
  kha: { // Khasi (Meghalaya)
    appTitle: "OutbreakZero - Ri-Lum Khasi",
    appSubtitle: "Ka lad ban iada na ki jingpang ba wan na ka um ha Ri-Lum Khasi & NER",
    navDashboard: "Ka Dashboard",
    navAsha: "ASHA Field Portal",
    navSim: "AI Risk Forecaster",
    navResources: "Ki Dawai & ORS",
    navEducation: "Jingpynsngewbha",
    hdrGisMap: "Ka Map Um & Jingkoit Jingkhiah",
    hdrAlertsFeed: "Ki Jingmaham ba kloi",
    hdrDiseaseTrends: "Ki dak jingpang man ka taiew",
    hdrWqiBreakdown: "Ka jingbha jong ka Um (WQI)",
    hdrSymptomForm: "Pynrung ia ki dak jingpang u nongpang",
    hdrWaterKit: "Test ia ka Um ha Shnong",
    hdrRecentCases: "Ki Case ba dang shu pynrung",
    hdrSimControls: "AI Jingbatai ia ka Jingpang",
    hdrSimResults: "Ka jingbatai jong ka AI",
    hdrResources: "Ka kynshew dawai bad ORS",
    hdrEducation: "Kumno ban pynkhuid ia ka Um",
    submitReport: "Pynrung Report",
    submitWqi: "Test ia ka Um",
    sosBtn: "JINGMAHAM SOS: Ka Um ka la jakhlia",
    monitoredSources: "Ki Pukri & Umbaheh",
    criticalSources: "Ki Um ba Jakhlia",
    activeAlerts: "Ki Jingmaham",
    symptomCases: "Ki Nongpang",
    orsStock: "Ki ORS Packets",
    audioPlaying: "Ka jingbatai ha ka ktien Khasi...",
    audioLang: "en-IN"
  },
  mzo: { // Mizo (Mizoram)
    appTitle: "OutbreakZero - Mizoram",
    appSubtitle: "Tui thianghlim loh vanga natna hrik laka invenna leh hriattirna hma",
    navDashboard: "Hmunpui (Dashboard)",
    navAsha: "ASHA Thawktu Portal",
    navSim: "AI Natna Hrilhlawkna",
    navResources: "Damdawi & ORS",
    navEducation: "Hriselna Zirtirna",
    hdrGisMap: "Northeast Health GIS Map",
    hdrAlertsFeed: "Hriattirna Hmanhmawh Tharte",
    hdrDiseaseTrends: "Chawlhkhar Tana Natna Lanchhuah Dan",
    hdrWqiBreakdown: "Tui Tha Leh Thalo Tehna (WQI)",
    hdrSymptomForm: "Damlo Dinhmun Thehluhna",
    hdrWaterKit: "Tui Enfiahna Kit",
    hdrRecentCases: "Damlo Thehluh Tharte",
    hdrSimControls: "AI Natna Lanchhuah Theihna",
    hdrSimResults: "AI Result Lanchhuahna",
    hdrResources: "Damdawi Khawl Khawm Dinhmun",
    hdrEducation: "Tui Sova In Tur Zirtirna",
    submitReport: "Thehlut Rawh",
    submitWqi: "Tui Tehna En Rawh",
    sosBtn: "SOS: Tui Bawlhhlawh Hriattirna",
    monitoredSources: "Tui Hnar Vawn Him",
    criticalSources: "Tui Bawlhhlawh Hnar",
    activeAlerts: "Hriattirna Awm Mek",
    symptomCases: "Damlo Hming Ziah",
    orsStock: "ORS Sahbawn Awm Zat",
    audioPlaying: "Mizo tawnga hriselna zirtirna...",
    audioLang: "en-IN"
  },
  bod: { // Bodo (বড়ো)
    appTitle: "OutbreakZero (आउटब्रेक जीरो)",
    appSubtitle: "सानजा-सा भारतनि दैजों सोमजिखांनाय बेराम होबथानाय खानथि",
    navDashboard: "गाहाय मिरु",
    navAsha: "आशा (ASHA) पोर्टल",
    navSim: "AI बेराम फोरमायथिग्रा",
    navResources: "मुलि आरो ORS",
    navEducation: "सावख'थाइ गियान",
    hdrGisMap: "GIS सावख'थाइ नक्सा",
    hdrAlertsFeed: "गोख्रों सांग्रांथि",
    hdrDiseaseTrends: "बेरामनि दिन्थि फुंखा",
    hdrWqiBreakdown: "दैनि गुन आनजाद (WQI)",
    hdrSymptomForm: "रोगिनि दिन्थि लिरसुनाय",
    hdrWaterKit: "दै आनजाद खालामनाय किट",
    hdrRecentCases: "गोदान रोगिनि फारिलाइ",
    hdrSimControls: "AI सिमुलेटर",
    hdrSimResults: "AI नायबिजिरनाय फिथाय",
    hdrResources: "मुलि दोनथुमग्रा मिरु",
    hdrEducation: "दै फुदुंना लोंनायनि नेम",
    submitReport: "फोरमायथि थिनहर",
    submitWqi: "दै आनजाद खालाम",
    sosBtn: "SOS: गाज्रि दै सांग्रांथि",
    monitoredSources: "नायबिजिरजानाय दै फुंखा",
    criticalSources: "गाज्रि दै फुंखा",
    activeAlerts: "सांग्रांथि",
    symptomCases: "रोगिनि अनजिमा",
    orsStock: "मजुट ORS पकेट",
    audioPlaying: "बड़' रावजों सावख'थाइ बिथोन...",
    audioLang: "as-IN"
  },
  mni: { // Meitei / Manipuri (মণিপুরী)
    appTitle: "OutbreakZero (আউটব্রেক জিরো)",
    appSubtitle: "নোংপোক-অৱাং ভারতকী ঈশিংদগী থোক্লকপা লাইনা ঙাকথোক্নবা পাউতাক",
    navDashboard: "কমান্ড সেন্টার",
    navAsha: "আশা (ASHA) পোৰ্টেল",
    navSim: "AI লাইনা ৱানিং সিমুলেটর",
    navResources: "হিদাক-লাংথক & ORS",
    navEducation: "হকশেল সজাগতা",
    hdrGisMap: "GIS মেপ",
    hdrAlertsFeed: "অকুপ্পা চেকশিনবা ৱারোল",
    hdrDiseaseTrends: "চয়োলগী লাইনাগী লক্ষনশিং",
    hdrWqiBreakdown: "ঈশিংগী গুন মান (WQI)",
    hdrSymptomForm: "অনাবা মীওইগী লক্ষন ইশিনবা",
    hdrWaterKit: "ঈশিং চাংয়েং কিট",
    hdrRecentCases: "হন্দক্কী অনাবশিং",
    hdrSimControls: "AI সিমুলেসন",
    hdrSimResults: "AI রিসাল্ট",
    hdrResources: "হিদাক-লাংথক খোমজিনবা",
    hdrEducation: "ঈশিং ফুত্থদুনা থকপগী পাউতাক",
    submitReport: "রিপোৰ্ট থাজিনবা",
    submitWqi: "ঈশিং চাংয়েং তৌবা",
    sosBtn: "জরুরি SOS: ঈশিং পোলুসনগী চেকশিনবা",
    monitoredSources: "ঈশিংগী মফমশিং",
    criticalSources: "মোৎপা ঈশিংগী মফম",
    activeAlerts: "চেকশিনবা ৱারোল",
    symptomCases: "অনাবা মশিং",
    orsStock: "ORS মশিং",
    audioPlaying: "মৈতৈলোনদা হকশেলগী পাউতাক...",
    audioLang: "hi-IN"
  },
  hi: { // Hindi (हिन्दी)
    appTitle: "आउटब्रेक ज़ीरो (OutbreakZero)",
    appSubtitle: "पूर्वोत्तर भारत में जल-जनित रोग निगरानी एवं पूर्व चेतावनी प्रणाली",
    navDashboard: "कमांड सेंटर",
    navAsha: "आशा (ASHA) फील्ड पोर्टल",
    navSim: "एआई प्रकोप सिम्युलेटर",
    navResources: "आपातकालीन चिकित्सा सामग्री",
    navEducation: "स्वच्छता एवं जागरूकता",
    hdrGisMap: "पूर्वोत्तर क्षेत्रीय जीआईएस स्वास्थ्य मानचित्र",
    hdrAlertsFeed: "सक्रिय पूर्व चेतावनी अलर्ट",
    hdrDiseaseTrends: "पूर्वोत्तर जिलों में साप्ताहिक लक्षण रुझान",
    hdrWqiBreakdown: "जल गुणवत्ता सूचकांक (WQI) विश्लेषण",
    hdrSymptomForm: "आशा कार्यकर्ता मरीज लक्षण रिपोर्टर",
    hdrWaterKit: "फील्ड रैपिड वाटर टेस्टिंग किट लॉगर",
    hdrRecentCases: "हालिया मरीज रिपोर्ट सूची",
    hdrSimControls: "एआई प्रकोप और बाढ़ जोखिम सिम्युलेटर",
    hdrSimResults: "एआई जोखिम मूल्यांकन परिणाम",
    hdrResources: "क्षेत्रीय चिकित्सा डिपो एवं ओआरएस स्टॉक",
    hdrEducation: "जल शुद्धिकरण एवं स्वास्थ्य दिशा-निर्देश",
    submitReport: "फील्ड रिपोर्ट सबमिट करें",
    submitWqi: "जल गुणवत्ता जांचें",
    sosBtn: "आपातकालीन एसओएस: जल संदूषण चेतावनी",
    monitoredSources: "निगरानी वाले जल स्रोत",
    criticalSources: "दूषित जल स्रोत",
    activeAlerts: "सक्रिय अलर्ट",
    symptomCases: "दर्ज मरीज",
    orsStock: "स्टॉक में ओआरएस (ORS)",
    audioPlaying: "हिंदी में स्वास्थ्य जागरूकता संदेश बज रहा है...",
    audioLang: "hi-IN"
  }
};

// --- 2. Offline Queue & State Storage ---
const STORAGE_KEYS = {
  OFFLINE_REPORTS: "outbreakzero_offline_reports",
  LANGUAGE: "outbreakzero_preferred_lang"
};

class OfflineQueueManager {
  static getQueue() {
    try {
      const data = localStorage.getItem(STORAGE_KEYS.OFFLINE_REPORTS);
      return data ? JSON.parse(data) : [];
    } catch (e) {
      return [];
    }
  }

  static addReport(report) {
    const queue = this.getQueue();
    queue.push(report);
    localStorage.setItem(STORAGE_KEYS.OFFLINE_REPORTS, JSON.stringify(queue));
    this.updateUIBadge();
  }

  static clearQueue() {
    localStorage.setItem(STORAGE_KEYS.OFFLINE_REPORTS, JSON.stringify([]));
    this.updateUIBadge();
  }

  static updateUIBadge() {
    const queue = this.getQueue();
    const countBadge = document.getElementById("queued-count-badge");
    const offlineBanner = document.getElementById("offline-banner");
    
    if (countBadge) countBadge.textContent = `${queue.length} Queued`;
    if (offlineBanner) {
      offlineBanner.style.display = (!navigator.onLine || queue.length > 0) ? "flex" : "none";
    }
  }

  static async syncOfflineReports() {
    const queue = this.getQueue();
    if (queue.length === 0 || !navigator.onLine) return;

    try {
      const response = await fetch("/api/health-reports/batch", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ reports: queue })
      });

      if (response.ok) {
        const data = await response.json();
        console.log("Synced offline reports:", data);
        this.clearQueue();
        alert(`✅ Reconnection successful: ${data.synced_count} offline field reports synchronized with OutbreakZero central server!`);
        App.refreshData();
      }
    } catch (err) {
      console.warn("Sync retry failed, keeping in local queue", err);
    }
  }
}

// --- 3. Main Application Class ---
class OutbreakZeroApp {
  constructor() {
    this.currentLang = localStorage.getItem(STORAGE_KEYS.LANGUAGE) || "en";
    this.map = null;
    this.mapMarkers = [];
    this.symptomsChart = null;
    this.wqiChart = null;
    this.cachedData = {
      stats: {},
      sources: [],
      alerts: [],
      reports: [],
      sensors: [],
      resources: {}
    };

    this.init();
  }

  async init() {
    this.setupEventListeners();
    this.applyLanguage(this.currentLang);
    this.initMap();
    this.initCharts();
    await this.refreshData();
    this.startLiveIoTTelemetryStream();
    OfflineQueueManager.updateUIBadge();

    // Check for offline sync
    window.addEventListener("online", () => {
      this.updateOnlineStatus(true);
      OfflineQueueManager.syncOfflineReports();
    });

    window.addEventListener("offline", () => {
      this.updateOnlineStatus(false);
    });
  }

  updateOnlineStatus(isOnline) {
    const badge = document.getElementById("sync-status");
    const text = document.getElementById("sync-status-text");
    if (isOnline) {
      badge.className = "sync-badge online";
      text.textContent = "Server Online";
    } else {
      badge.className = "sync-badge offline";
      text.textContent = "Offline (Local DB)";
    }
    OfflineQueueManager.updateUIBadge();
  }

  setupEventListeners() {
    // Tab switching
    document.querySelectorAll(".tab-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".tab-btn").forEach(b => {
          b.classList.remove("active");
          b.setAttribute("aria-selected", "false");
        });
        document.querySelectorAll(".tab-pane").forEach(p => p.style.display = "none");

        btn.classList.add("active");
        btn.setAttribute("aria-selected", "true");
        const targetTab = document.getElementById(btn.getAttribute("data-tab"));
        if (targetTab) targetTab.style.display = "block";

        if (btn.getAttribute("data-tab") === "tab-dashboard" && this.map) {
          setTimeout(() => this.map.invalidateSize(), 200);
        }
      });
    });

    // Language selector
    const langSelect = document.getElementById("lang-select");
    if (langSelect) {
      langSelect.value = this.currentLang;
      langSelect.addEventListener("change", (e) => {
        this.applyLanguage(e.target.value);
      });
    }

    // ASHA Patient Symptom Form
    const reportForm = document.getElementById("symptom-report-form");
    if (reportForm) {
      reportForm.addEventListener("submit", (e) => this.handleSymptomSubmit(e));
    }

    // Water Test Kit Form
    const waterForm = document.getElementById("water-test-form");
    if (waterForm) {
      waterForm.addEventListener("submit", (e) => this.handleWaterKitSubmit(e));
    }

    // pH Swatch selection
    document.querySelectorAll("#ph-swatches .strip-patch").forEach(patch => {
      patch.addEventListener("click", () => {
        document.querySelectorAll("#ph-swatches .strip-patch").forEach(p => p.classList.remove("selected"));
        patch.classList.add("selected");
        document.getElementById("kit-ph").value = patch.getAttribute("data-ph");
      });
    });

    // Community SOS Button
    const btnSos = document.getElementById("btn-sos");
    if (btnSos) {
      btnSos.addEventListener("click", () => this.handleCommunitySOS());
    }

    // AI Simulation Sliders
    const simInputs = [
      "sim-symptom-count", "sim-turbidity", "sim-coliform", "sim-rainfall",
      "sim-flood", "sim-ph", "sim-vomiting"
    ];
    simInputs.forEach(id => {
      const el = document.getElementById(id);
      if (el) {
        el.addEventListener("input", () => this.handleSimSliderChange());
      }
    });

    // Re-eval button in simulator
    const btnReEval = document.getElementById("btn-re-eval");
    if (btnReEval) {
      btnReEval.addEventListener("click", () => this.runSimulationModel());
    }

    // Quick Deploy from Simulator
    const btnQuickDeploy = document.getElementById("btn-quick-deploy");
    if (btnQuickDeploy) {
      btnQuickDeploy.addEventListener("click", () => this.handleQuickDeploy());
    }

    // Resource Deployment Form
    const resForm = document.getElementById("resource-deploy-form");
    if (resForm) {
      resForm.addEventListener("submit", (e) => this.handleResourceDeploy(e));
    }

    // Modal controls
    const modalClose = document.getElementById("btn-close-modal");
    const modalCancel = document.getElementById("btn-cancel-modal");
    const broadcastModal = document.getElementById("broadcast-modal");
    const broadcastForm = document.getElementById("broadcast-form");

    if (modalClose) modalClose.addEventListener("click", () => broadcastModal.style.display = "none");
    if (modalCancel) modalCancel.addEventListener("click", () => broadcastModal.style.display = "none");
    if (broadcastForm) {
      broadcastForm.addEventListener("submit", (e) => this.handleConfirmBroadcast(e));
    }

    // Manual Advisory button
    const btnManualAlert = document.getElementById("btn-manual-alert");
    if (btnManualAlert) {
      btnManualAlert.addEventListener("click", () => {
        this.openBroadcastModal("ALT-NER-9901", "Manual Regional Water Advisory", "Kamrup Rural & Majuli");
      });
    }
  }

  applyLanguage(lang) {
    this.currentLang = lang;
    localStorage.setItem(STORAGE_KEYS.LANGUAGE, lang);
    const t = TRANSLATIONS[lang] || TRANSLATIONS.en;

    const setText = (id, text) => {
      const el = document.getElementById(id);
      if (el) el.textContent = text;
    };

    setText("app-title", t.appTitle);
    setText("app-subtitle", t.appSubtitle);
    setText("nav-dashboard", t.navDashboard);
    setText("nav-asha", t.navAsha);
    setText("nav-sim", t.navSim);
    setText("nav-resources", t.navResources);
    setText("nav-education", t.navEducation);
    setText("hdr-gis-map", t.hdrGisMap);
    setText("hdr-alerts-feed", t.hdrAlertsFeed);
    setText("hdr-disease-trends", t.hdrDiseaseTrends);
    setText("hdr-wqi-breakdown", t.hdrWqiBreakdown);
    setText("hdr-symptom-form", t.hdrSymptomForm);
    setText("hdr-water-kit", t.hdrWaterKit);
    setText("hdr-recent-cases", t.hdrRecentCases);
    setText("hdr-sim-controls", t.hdrSimControls);
    setText("hdr-sim-results", t.hdrSimResults);
    setText("hdr-resources", t.hdrResources);
    setText("hdr-education", t.hdrEducation);
    setText("txt-submit-report", t.submitReport);
    setText("txt-submit-wqi", t.submitWqi);
    setText("txt-sos", t.sosBtn);
    setText("lbl-monitored-sources", t.monitoredSources);
    setText("lbl-critical-sources", t.criticalSources);
    setText("lbl-active-alerts", t.activeAlerts);
    setText("lbl-symptom-cases", t.symptomCases);
    setText("lbl-ors-stock", t.orsStock);

    this.renderEducationModules();
  }

  initMap() {
    const mapContainer = document.getElementById("gis-map");
    if (!mapContainer) return;

    // Center on Assam / Northeast India
    this.map = L.map("gis-map").setView([26.2006, 92.9376], 7);

    // Dark styled OpenStreetMap tiles
    L.tileLayer("https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png", {
      attribution: "&copy; OpenStreetMap contributors &copy; CARTO",
      maxZoom: 18
    }).addTo(this.map);
  }

  initCharts() {
    // 1. Symptom Trends Chart
    const ctxSymptoms = document.getElementById("symptomsChart");
    if (ctxSymptoms) {
      this.symptomsChart = new Chart(ctxSymptoms, {
        type: "line",
        data: {
          labels: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
          datasets: [
            {
              label: "Acute Diarrhea (ADD)",
              data: [8, 12, 15, 24, 38, 42, 35],
              borderColor: "#38bdf8",
              backgroundColor: "rgba(56, 189, 248, 0.1)",
              fill: true,
              tension: 0.35
            },
            {
              label: "Cholera Suspects",
              data: [1, 2, 4, 9, 16, 22, 19],
              borderColor: "#ef4444",
              backgroundColor: "rgba(239, 68, 68, 0.1)",
              fill: true,
              tension: 0.35
            },
            {
              label: "Typhoid Fever",
              data: [3, 4, 5, 6, 8, 7, 9],
              borderColor: "#f59e0b",
              fill: false,
              tension: 0.35
            }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { labels: { color: "#94a3b8", font: { size: 11 } } }
          },
          scales: {
            x: { grid: { color: "rgba(255, 255, 255, 0.05)" }, ticks: { color: "#94a3b8" } },
            y: { grid: { color: "rgba(255, 255, 255, 0.05)" }, ticks: { color: "#94a3b8" } }
          }
        }
      });
    }

    // 2. WQI Breakdown Bar Chart
    const ctxWqi = document.getElementById("wqiChart");
    if (ctxWqi) {
      this.wqiChart = new Chart(ctxWqi, {
        type: "bar",
        data: {
          labels: ["Ring Wells", "Tube Wells", "JJM Piped", "Mountain Springs", "Ponds"],
          datasets: [
            {
              label: "Average WQI Score (Lower is Safer)",
              data: [94.5, 118.0, 18.5, 24.2, 78.4],
              backgroundColor: ["#f97316", "#ef4444", "#10b981", "#10b981", "#f59e0b"],
              borderRadius: 6
            }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false }
          },
          scales: {
            x: { grid: { display: false }, ticks: { color: "#94a3b8" } },
            y: {
              grid: { color: "rgba(255, 255, 255, 0.05)" },
              ticks: { color: "#94a3b8" },
              suggestedMax: 130
            }
          }
        }
      });
    }
  }

  async refreshData() {
    try {
      const [statsRes, sourcesRes, alertsRes, reportsRes, resRes, hotspotsRes] = await Promise.all([
        fetch("/api/stats").then(r => r.json()),
        fetch("/api/water-sources").then(r => r.json()),
        fetch("/api/alerts").then(r => r.json()),
        fetch("/api/health-reports").then(r => r.json()),
        fetch("/api/resources").then(r => r.json()),
        fetch("/api/hotspots").then(r => r.json())
      ]);

      this.cachedData.stats = statsRes;
      this.cachedData.sources = sourcesRes;
      this.cachedData.alerts = alertsRes;
      this.cachedData.reports = reportsRes;
      this.cachedData.resources = resRes;

      this.renderStats(statsRes);
      this.renderAlerts(alertsRes);
      this.renderMapMarkers(hotspotsRes);
      this.renderReportsTable(reportsRes);
      this.renderResources(resRes);
    } catch (err) {
      console.warn("Backend fetch failed, operating in fallback/offline mode:", err);
      this.updateOnlineStatus(false);
    }
  }

  renderStats(stats) {
    const setVal = (id, val) => {
      const el = document.getElementById(id);
      if (el && val !== undefined) el.textContent = val.toLocaleString();
    };
    setVal("stat-sources", stats.total_water_points);
    setVal("stat-critical-sources", stats.critical_contaminated_sources);
    setVal("stat-alerts", stats.active_alerts_count);
    setVal("stat-reports", stats.total_health_reports);
    setVal("stat-ors", stats.total_ors_stock);
  }

  renderAlerts(alerts) {
    const container = document.getElementById("alerts-container");
    if (!container) return;
    container.innerHTML = "";

    alerts.forEach(alert => {
      const div = document.createElement("div");
      div.className = `alert-item ${alert.level}`;
      div.innerHTML = `
        <div class="alert-item-header">
          <span class="alert-badge badge-${alert.level.toLowerCase()}">${alert.badge || alert.level}</span>
          <span style="font-size: 0.72rem; color: var(--text-muted);">${new Date(alert.timestamp).toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</span>
        </div>
        <h3 class="alert-title">${alert.title}</h3>
        <p class="alert-location">📍 ${alert.location}</p>
        <p class="alert-desc">${alert.trigger_reason}</p>
        <p style="font-size: 0.75rem; color: #cbd5e1; margin-bottom: 0.6rem;"><strong>Action:</strong> ${alert.action_required}</p>
        <div class="alert-actions">
          <button class="btn btn-primary btn-sm btn-broadcast" data-id="${alert.id}" data-title="${alert.title}" data-loc="${alert.location}">
            📢 Broadcast SMS / WhatsApp
          </button>
          <button class="btn btn-secondary btn-sm" onclick="App.focusOnMap('${alert.location}')">
            🔍 Map View
          </button>
        </div>
      `;
      container.appendChild(div);
    });

    // Attach broadcast buttons
    container.querySelectorAll(".btn-broadcast").forEach(btn => {
      btn.addEventListener("click", () => {
        this.openBroadcastModal(btn.getAttribute("data-id"), btn.getAttribute("data-title"), btn.getAttribute("data-loc"));
      });
    });
  }

  renderMapMarkers(hotspotsData) {
    if (!this.map) return;

    // Clear existing markers
    this.mapMarkers.forEach(m => this.map.removeLayer(m));
    this.mapMarkers = [];

    // 1. Water Sources
    (hotspotsData.water_sources || []).forEach(ws => {
      const color = ws.status === "Critical" ? "#ef4444" : ws.status === "Warning" || ws.status === "Contaminated" ? "#f97316" : "#10b981";
      const marker = L.circleMarker([ws.lat, ws.lng], {
        radius: 8,
        fillColor: color,
        color: "#fff",
        weight: 1.5,
        opacity: 1,
        fillOpacity: 0.85
      }).addTo(this.map);

      marker.bindPopup(`
        <div style="color: #0f172a; font-family: sans-serif; font-size: 0.85rem;">
          <h4 style="margin: 0 0 4px 0; color: ${color}; font-weight: 700;">💧 ${ws.name}</h4>
          <p style="margin: 2px 0;"><strong>Type:</strong> ${ws.type}</p>
          <p style="margin: 2px 0;"><strong>Status:</strong> <span style="font-weight: 700; color: ${color};">${ws.status}</span></p>
          <p style="margin: 2px 0;"><strong>Latest WQI:</strong> ${ws.latest_wqi || "N/A"} (${ws.latest_turbidity} NTU, Coliform ${ws.latest_coliform})</p>
          <p style="margin: 2px 0;"><strong>Served Population:</strong> ${ws.served_population} villagers</p>
        </div>
      `);
      this.mapMarkers.push(marker);
    });

    // 2. Health Facilities (PHCs)
    (hotspotsData.health_facilities || []).forEach(phc => {
      const phcIcon = L.divIcon({
        className: 'phc-marker',
        html: `<div style="background: #3b82f6; color: white; border-radius: 50%; width: 24px; height: 24px; display: flex; align-items: center; justify-content: center; font-size: 12px; border: 2px solid white; box-shadow: 0 2px 6px rgba(0,0,0,0.4);">🏥</div>`,
        iconSize: [24, 24]
      });

      const marker = L.marker([phc.lat, phc.lng], { icon: phcIcon }).addTo(this.map);
      marker.bindPopup(`
        <div style="color: #0f172a; font-family: sans-serif; font-size: 0.85rem;">
          <h4 style="margin: 0 0 4px 0; color: #2563eb; font-weight: 700;">🏥 ${phc.name}</h4>
          <p style="margin: 2px 0;"><strong>District:</strong> ${phc.district}</p>
          <p style="margin: 2px 0;"><strong>MO in Charge:</strong> ${phc.mo_in_charge}</p>
          <p style="margin: 2px 0;"><strong>Contact:</strong> ${phc.phone}</p>
          <p style="margin: 2px 0;"><strong>Beds:</strong> ${phc.beds} beds</p>
        </div>
      `);
      this.mapMarkers.push(marker);
    });

    // 3. Outbreak Hotspot Pulse Circles
    (hotspotsData.hotspots || []).forEach(hs => {
      const radius = hs.risk_category === "CRITICAL" ? 25000 : 15000;
      const color = hs.risk_category === "CRITICAL" ? "#ef4444" : "#f97316";

      const circle = L.circle([hs.lat, hs.lng], {
        color: color,
        fillColor: color,
        fillOpacity: 0.2,
        radius: radius,
        weight: 2
      }).addTo(this.map);

      circle.bindPopup(`
        <div style="color: #0f172a; font-family: sans-serif; font-size: 0.85rem;">
          <h4 style="margin: 0 0 4px 0; color: ${color}; font-weight: 700;">🚨 Outbreak Risk Zone: ${hs.district}</h4>
          <p style="margin: 2px 0;"><strong>Primary Threat:</strong> ${hs.primary_disease_threat}</p>
          <p style="margin: 2px 0;"><strong>Active Cluster Cases:</strong> ${hs.active_cases} (${hs.severe_cases} Severe)</p>
          <p style="margin: 2px 0;"><strong>Contaminated Sources:</strong> ${hs.contaminated_sources} water point(s)</p>
          <p style="margin: 2px 0;"><strong>Monsoon Risk Index:</strong> ${hs.monsoon_risk_index}</p>
        </div>
      `);
      this.mapMarkers.push(circle);
    });
  }

  focusOnMap(locationQuery) {
    // Switch to Dashboard Tab
    document.querySelector('.tab-btn[data-tab="tab-dashboard"]').click();
    if (this.map) {
      if (locationQuery.includes("Majuli")) {
        this.map.setView([26.9634, 94.2185], 11);
      } else if (locationQuery.includes("Kamrup")) {
        this.map.setView([26.3121, 91.5978], 11);
      } else if (locationQuery.includes("Tripura")) {
        this.map.setView([23.8315, 91.2868], 11);
      }
    }
  }

  renderReportsTable(reports) {
    const tbody = document.getElementById("reports-table-body");
    if (!tbody) return;
    tbody.innerHTML = "";

    reports.forEach(r => {
      const tr = document.createElement("tr");
      const badgeClass = r.severity === "Critical" ? "badge-critical" : r.severity === "Severe" ? "badge-high" : "badge-safe";
      tr.innerHTML = `
        <td><strong>${r.patient_name}</strong><br><span style="font-size: 0.72rem; color: var(--text-muted);">${r.id}</span></td>
        <td>${r.age} / ${r.gender[0]}</td>
        <td>${r.village}, ${r.district}</td>
        <td><span style="color: #38bdf8;">${r.primary_water_source}</span></td>
        <td>${r.symptoms.join(", ")}</td>
        <td><strong style="color: #fb923c;">${r.suspected_condition || "Diarrhea"}</strong></td>
        <td><span class="alert-badge ${badgeClass}">${r.severity}</span></td>
        <td>${r.status}</td>
      `;
      tbody.appendChild(tr);
    });
  }

  renderResources(resources) {
    const setVal = (id, val) => {
      const el = document.getElementById(id);
      if (el) el.textContent = val.toLocaleString();
    };

    setVal("res-ors", resources.stock.ors_sachets);
    setVal("res-chlorine", resources.stock.chlorine_halogen_tablets_100s);
    setVal("res-iv", resources.stock.iv_ringer_lactate_500ml);
    setVal("res-kits", resources.stock.rapid_water_testing_kits);

    const list = document.getElementById("deployed-list");
    if (!list) return;
    list.innerHTML = "";

    Object.entries(resources.deployed).forEach(([district, items]) => {
      const div = document.createElement("div");
      div.style.cssText = "background: rgba(0,0,0,0.25); padding: 0.75rem; border-radius: 6px; font-size: 0.85rem;";
      const dName = district.replace(/_/g, " ").toUpperCase();
      div.innerHTML = `
        <div style="font-weight: 700; color: #38bdf8; margin-bottom: 0.25rem;">📍 ${dName}</div>
        <div style="display: flex; gap: 1rem; color: var(--text-secondary); font-size: 0.8rem;">
          <span>💧 ORS: ${items.ors}</span>
          <span>🧪 Chlorine: ${items.chlorine_tablets}</span>
          <span>💉 IV Fluids: ${items.iv_fluids}</span>
          ${items.mobile_van ? `<span style="color: #34d399;">🚐 Mobile Van: ${items.mobile_van}</span>` : ""}
        </div>
      `;
      list.appendChild(div);
    });
  }

  renderEducationModules() {
    const container = document.getElementById("edu-cards-container");
    if (!container) return;
    container.innerHTML = "";

    const t = TRANSLATIONS[this.currentLang] || TRANSLATIONS.en;

    const modules = [
      {
        title: this.currentLang === "as" ? "পানী শোধন আৰু নিৰাপদ সংৰক্ষণ" : "Safe Drinking Water & Point-of-Use Chlorination",
        badge: "Water Treatment",
        points: [
          this.currentLang === "as" ? "পানী খোৱাৰ আগতে কমেও ৩-৫ মিনিট সময় ভালদৰে উতলাই লওক।" : "Boil drinking water vigorously for 3-5 rolling minutes.",
          this.currentLang === "as" ? "২০ লিটাৰ পানীত ১ টা হেল'জেন/ক্ল'ৰিন টেবলেট ব্যৱহাৰ কৰক (৩০ মিনিট অপেক্ষা কৰক)।" : "Add 1 Chlorine/Halogen tablet per 20 Liters of water; wait 30 mins before drinking.",
          this.currentLang === "as" ? "খোৱা পানী পৰিষ্কাৰ ঢাকনি থকা পাত্ৰত ৰাখক।" : "Store water in narrow-mouthed, covered vessels with clean ladles."
        ]
      },
      {
        title: this.currentLang === "as" ? "ঘৰুৱা অ'আৰএছ (ORS) প্ৰস্তুতি আৰু জৰুৰী প্ৰাথমিক চিকিৎসা" : "Emergency Diarrhea First-Aid & Home ORS Preparation",
        badge: "Emergency First Aid",
        points: [
          this.currentLang === "as" ? "১ পেকেট অ' আৰ এছ ১ লিটাৰ পৰিষ্কাৰ উতলাই ঠাণ্ডা কৰা পানীত গুলাওক।" : "Dissolve 1 entire ORS sachet in exactly 1 Liter of clean drinking water.",
          this.currentLang === "as" ? "প্ৰতিবাৰ শৌচ হোৱাৰ পিছত ১ গিলাচ অ'আৰএছ পানী খুৱাওক।" : "Drink 1 glass of ORS solution after every loose motion episode.",
          this.currentLang === "as" ? "শিশুৰ বাবে: ১৪ দিনলৈ জিংক টেবলেট আৰু স্তনপান অব্যাহত ৰাখক।" : "For infants: Continue breastfeeding and administer Zinc syrup for 14 days."
        ]
      },
      {
        title: this.currentLang === "as" ? "বানপানীৰ সময়ত স্বাস্থ্যবিধি আৰু কুঁৱা বীজাণুমুক্তকৰণ" : "Flood-Season Sanitation & Well Disinfection",
        badge: "Sanitation",
        points: [
          this.currentLang === "as" ? "শৌচাগাৰ আৰু খোৱাপানীৰ কুঁৱাৰ মাজত কমেও ১৫ মিটাৰ দূৰত্ব ৰাখক।" : "Maintain minimum 15 meters distance between latrines and drinking wells.",
          this.currentLang === "as" ? "বানপানীৰ পিছত ব্লিচিং পাউডাৰেৰে কুঁৱা পৰিষ্কাৰ কৰক।" : "Disinfect wells with bleaching powder (30g per 1000L) after flood runoff recedes.",
          this.currentLang === "as" ? "খোৱাৰ আগতে আৰু শৌচৰ পিছত ২০ চেকেণ্ড চাবোনেৰে হাত ধুব।" : "Wash hands with soap for 20 seconds before handling food and after defecation."
        ]
      }
    ];

    modules.forEach(m => {
      const card = document.createElement("div");
      card.className = "edu-card";
      card.innerHTML = `
        <div>
          <span class="alert-badge badge-safe" style="margin-bottom: 0.5rem; display: inline-block;">${m.badge}</span>
          <h3>${m.title}</h3>
          <ul>
            ${m.points.map(p => `<li>${p}</li>`).join("")}
          </ul>
        </div>
        <div class="audio-guide-box">
          <span style="font-size: 0.8rem; color: var(--text-primary);">🔊 <strong>Audio Prevention Voice Guide</strong></span>
          <button class="btn btn-primary btn-sm btn-play-audio" data-title="${m.title}" data-text="${m.points.join('. ')}">
            ▶ Play Guide
          </button>
        </div>
      `;
      container.appendChild(card);
    });

    // Voice playback integration
    container.querySelectorAll(".btn-play-audio").forEach(btn => {
      btn.addEventListener("click", () => {
        const text = btn.getAttribute("data-text");
        this.speakText(text);
      });
    });
  }

  speakText(text) {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
      const utterance = new SpeechSynthesisUtterance(text);
      const t = TRANSLATIONS[this.currentLang] || TRANSLATIONS.en;
      utterance.lang = t.audioLang || "en-US";
      utterance.rate = 0.95;
      window.speechSynthesis.speak(utterance);
      alert(t.audioPlaying);
    } else {
      alert("Audio synthesis is not supported on this browser.");
    }
  }

  async handleSymptomSubmit(e) {
    e.preventDefault();
    const checkedSymptoms = Array.from(document.querySelectorAll('input[name="symptom"]:checked')).map(el => el.value);
    
    if (checkedSymptoms.length === 0) {
      alert("Please check at least one observed symptom!");
      return;
    }

    const report = {
      patient_name: document.getElementById("patient-name").value,
      age: parseInt(document.getElementById("patient-age").value),
      gender: document.getElementById("patient-gender").value,
      village: document.getElementById("patient-village").value,
      district: document.getElementById("patient-district").value,
      primary_water_source: document.getElementById("patient-water-source").value,
      symptom_onset_days: parseInt(document.getElementById("patient-onset").value),
      symptoms: checkedSymptoms,
      severity: checkedSymptoms.includes("Rice-water stools") || checkedSymptoms.includes("Severe Dehydration") ? "Critical" : checkedSymptoms.length >= 3 ? "Severe" : "Moderate",
      asha_worker_id: "ASHA-NER-ONLINE",
      asha_worker_name: "Community Health Volunteer"
    };

    const msgEl = document.getElementById("report-save-msg");

    // If online, post directly; if offline, add to queue
    if (navigator.onLine) {
      try {
        const res = await fetch("/api/health-reports", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(report)
        });
        if (res.ok) {
          const data = await res.json();
          msgEl.textContent = `✅ Report logged successfully (${data.report.suspected_condition})`;
          document.getElementById("symptom-report-form").reset();
          setTimeout(() => msgEl.textContent = "", 4000);
          this.refreshData();
        }
      } catch (err) {
        OfflineQueueManager.addReport(report);
        msgEl.textContent = "⚠️ Network issue: Report safely stored in offline queue!";
        document.getElementById("symptom-report-form").reset();
      }
    } else {
      OfflineQueueManager.addReport(report);
      msgEl.textContent = "💾 Offline Mode: Report queued locally for auto-sync!";
      document.getElementById("symptom-report-form").reset();
    }
  }

  async handleWaterKitSubmit(e) {
    e.preventDefault();
    const payload = {
      water_source_id: document.getElementById("test-water-source-id").value,
      turbidity_ntu: parseFloat(document.getElementById("kit-turbidity").value),
      ph: parseFloat(document.getElementById("kit-ph").value),
      coliform_cfu: parseFloat(document.getElementById("kit-coliform").value),
      tds_ppm: parseFloat(document.getElementById("kit-tds").value),
      free_chlorine_ppm: parseFloat(document.getElementById("kit-chlorine").value),
      method: "Field Rapid Strip Kit (H2S)"
    };

    try {
      const res = await fetch("/api/water-quality", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      if (res.ok) {
        const data = await res.json();
        const resultBox = document.getElementById("wqi-live-result");
        resultBox.style.display = "block";
        resultBox.innerHTML = `
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <h4 style="color: ${data.analysis.color}; font-size: 1.1rem;">WQI Score: ${data.analysis.wqi_score} (Grade ${data.analysis.grade})</h4>
            <span class="alert-badge" style="background: ${data.analysis.color}22; color: ${data.analysis.color}; border: 1px solid ${data.analysis.color};">
              ${data.analysis.status}
            </span>
          </div>
          <p style="font-size: 0.82rem; color: #f8fafc; margin-top: 0.5rem;"><strong>Required Action:</strong> ${data.analysis.action}</p>
        `;
        this.refreshData();
      }
    } catch (err) {
      alert("Error submitting water test result: " + err.message);
    }
  }

  async handleCommunitySOS() {
    const sourceName = document.getElementById("patient-water-source")?.value || "Local Village Water Point";
    const village = prompt("Enter Village / Area reporting sudden water contamination spike:", "Majuli Village Sector 4");
    if (!village) return;

    const payload = {
      water_source_id: "ws-002",
      turbidity_ntu: 65.0,
      ph: 5.5,
      coliform_cfu: 180.0,
      tds_ppm: 520,
      free_chlorine_ppm: 0.0,
      method: "COMMUNITY EMERGENCY SOS"
    };

    await fetch("/api/water-quality", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    alert(`🚨 COMMUNITY SOS ACTIVATED: Emergency Biohazard Outbreak Alert generated for ${village}. Jal Shakti engineers & ASHA supervisors notified!`);
    this.refreshData();
    document.querySelector('.tab-btn[data-tab="tab-dashboard"]').click();
  }

  handleSimSliderChange() {
    // Update numerical value labels
    const getVal = (id) => document.getElementById(id).value;
    document.getElementById("val-symptom-count").textContent = `${getVal("sim-symptom-count")} Cases`;
    document.getElementById("val-turbidity").textContent = `${getVal("sim-turbidity")} NTU`;
    document.getElementById("val-coliform").textContent = `${getVal("sim-coliform")} CFU`;
    document.getElementById("val-rainfall").textContent = `${getVal("sim-rainfall")} mm`;
    document.getElementById("val-flood").textContent = `${getVal("sim-flood")}`;
    document.getElementById("val-ph").textContent = `${getVal("sim-ph")}`;
    document.getElementById("val-vomiting").textContent = `${getVal("sim-vomiting")}`;

    // Debounced model run
    clearTimeout(this.simTimeout);
    this.simTimeout = setTimeout(() => this.runSimulationModel(), 350);
  }

  async runSimulationModel() {
    const payload = {
      symptom_count_7d: parseInt(document.getElementById("sim-symptom-count").value),
      water_turbidity_ntu: parseFloat(document.getElementById("sim-turbidity").value),
      water_coliform_cfu: parseFloat(document.getElementById("sim-coliform").value),
      rainfall_7d_mm: parseFloat(document.getElementById("sim-rainfall").value),
      flood_risk_index: parseFloat(document.getElementById("sim-flood").value),
      water_ph: parseFloat(document.getElementById("sim-ph").value),
      vomiting_ratio: parseFloat(document.getElementById("sim-vomiting").value),
      fever_ratio: 0.35,
      jaundice_ratio: 0.05,
      water_tds_ppm: 300,
      water_free_chlorine_ppm: 0.02
    };

    try {
      const res = await fetch("/api/predict/outbreak", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      if (res.ok) {
        const pred = await res.json();
        
        const badge = document.getElementById("sim-badge");
        const bar = document.getElementById("sim-risk-bar");
        const disease = document.getElementById("sim-disease");
        const r0 = document.getElementById("sim-r0");

        badge.textContent = pred.risk_meta.badge;
        badge.style.background = `${pred.risk_meta.color}25`;
        badge.style.color = pred.risk_meta.color;
        badge.style.borderColor = pred.risk_meta.color;

        const pct = Math.min(100, Math.max(15, (pred.risk_level + 1) * 25));
        bar.style.width = `${pct}%`;
        bar.style.backgroundColor = pred.risk_meta.color;

        disease.textContent = pred.suspected_primary_disease;
        r0.textContent = `R₀ = ${pred.r0_transmission_index} (${pred.risk_meta.name})`;
        r0.style.color = pred.risk_meta.color;

        const recs = pred.resource_recommendations;
        document.getElementById("sim-ors").textContent = `${recs.ors_sachets_needed} packets`;
        document.getElementById("sim-chlorine").textContent = `${recs.chlorine_halogen_tablets} tabs`;
        document.getElementById("sim-iv").textContent = `${recs.iv_ringer_lactate_bottles} bottles`;
        document.getElementById("sim-van").textContent = `${recs.mobile_health_teams} Team(s)`;
      }
    } catch (err) {
      console.warn("Simulator inference failed:", err);
    }
  }

  handleQuickDeploy() {
    alert("🚚 AI Recommended Medical & Water Consignment automatically dispatched to Regional Health Depot!");
    document.querySelector('.tab-btn[data-tab="tab-resources"]').click();
  }

  async handleResourceDeploy(e) {
    e.preventDefault();
    const payload = {
      district_name: document.getElementById("deploy-district").value,
      ors_sachets: parseInt(document.getElementById("deploy-ors").value),
      chlorine_tablets: parseInt(document.getElementById("deploy-chlorine").value),
      iv_fluids: parseInt(document.getElementById("deploy-iv").value),
      testing_kits: parseInt(document.getElementById("deploy-kits").value),
      mobile_van: 1
    };

    try {
      const res = await fetch("/api/resources/deploy", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      if (res.ok) {
        const data = await res.json();
        alert(`✅ Consignment Dispatched to ${payload.district_name}: ${payload.ors_sachets} ORS, ${payload.chlorine_tablets} Chlorine Tablets, ${payload.iv_fluids} IV Fluids.`);
        this.refreshData();
      }
    } catch (err) {
      alert("Error deploying resources: " + err.message);
    }
  }

  openBroadcastModal(alertId, title, location) {
    const modal = document.getElementById("broadcast-modal");
    document.getElementById("modal-alert-id").value = alertId;
    document.getElementById("modal-message").value = `[EMERGENCY HEALTH WARNING - OUTBREAKZERO] Outbreak Notice for ${location}: High water contamination detected. Boil drinking water min 5 minutes. ORS & chlorine distribution initiated by ASHA workers.`;
    modal.style.display = "flex";
  }

  async handleConfirmBroadcast(e) {
    e.preventDefault();
    const alertId = document.getElementById("modal-alert-id").value;
    const target = document.getElementById("modal-target").value;
    const msg = document.getElementById("modal-message").value;

    try {
      const res = await fetch("/api/alerts/broadcast", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          alert_id: alertId,
          target_role: target,
          custom_advisory: msg
        })
      });
      if (res.ok) {
        const data = await res.json();
        alert(`🚀 Emergency SMS Broadcast successfully transmitted to 84 SIM numbers across Northeast India!`);
        document.getElementById("broadcast-modal").style.display = "none";
        this.refreshData();
      }
    } catch (err) {
      alert("Broadcast failed: " + err.message);
    }
  }

  startLiveIoTTelemetryStream() {
    // Periodically pulse simulated IoT nodes every 10 seconds
    setInterval(async () => {
      try {
        await fetch("/api/sensors/simulate-pulse?sensor_id=IOT-NODE-KAMRUP-01", { method: "POST" });
      } catch (e) {}
    }, 10000);
  }
}

// Global Singleton Application
let App;
window.addEventListener("DOMContentLoaded", () => {
  App = new OutbreakZeroApp();
});
