import React, { useState, useEffect, useRef } from 'react';
import { MapPin, Phone, Clock, Wind, ShieldCheck, CreditCard, Menu, X, ChevronRight, CheckCircle2, Gift, Percent, Star, Heart, Sparkles } from 'lucide-react';

// Координаты салонов в Челябинске (примерные для реализации меток)
const locations = [
  { id: 1, addr: 'ул. Новороссийская, 102', lat: 55.1245, lng: 61.4582 },
  { id: 2, addr: 'ул. Новороссийская, 9', lat: 55.1321, lng: 61.4412 },
  { id: 3, addr: 'ул. Гагарина, 27', lat: 55.1385, lng: 61.4321 },
  { id: 4, addr: 'ул. Энергетиков, 21Б', lat: 55.1298, lng: 61.4288 },
  { id: 5, addr: 'ул. Овчинникова, 12', lat: 55.1482, lng: 61.4012 },
  { id: 6, addr: 'ул. Гагарина, 4', lat: 55.1512, lng: 61.4356 },
  { id: 7, addr: 'ул. Коммунаров, 17', lat: 55.1421, lng: 61.4489 },
  { id: 8, addr: 'просп. Победы, 13', lat: 55.1782, lng: 61.4234 },
  { id: 9, addr: 'ул. Энгельса, 44В', lat: 55.1598, lng: 61.3912 },
  { id: 10, addr: 'просп. Ленина, 86', lat: 55.1582, lng: 61.3785 },
  { id: 11, addr: 'ул. Труда, 166', lat: 55.1689, lng: 61.3982 },
  { id: 12, addr: 'просп. Победы, 168', lat: 55.1845, lng: 61.3921 },
  { id: 13, addr: 'ул. Академика Макеева, 17', lat: 55.1612, lng: 61.2856 },
  { id: 14, addr: 'просп. Героя России Е.Н. Родионова, 11', lat: 55.1821, lng: 61.2745 },
  { id: 15, addr: 'ул. 3-го Интернационала, 119', lat: 55.1656, lng: 61.4112 },
  { id: 16, addr: 'ул. Братьев Кашириных, 102', lat: 55.1765, lng: 61.3212 },
  { id: 17, addr: 'Комсомольский просп., 103', lat: 55.1921, lng: 61.3121 },
  { id: 18, addr: 'ул. Красного Урала, 8', lat: 55.1982, lng: 61.3545 },
  { id: 19, addr: 'просп. Победы, 348, стр. 1', lat: 55.1912, lng: 61.2912 }
];

const useScrollAnimation = () => {
  const [isVisible, setIsVisible] = useState(false);
  const domRef = useRef();
  useEffect(() => {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => { if (entry.isIntersecting) setIsVisible(true); });
    }, { threshold: 0.1 });
    if (domRef.current) observer.observe(domRef.current);
    return () => { if (domRef.current) observer.unobserve(domRef.current); };
  }, []);
  return { isVisible, domRef };
};

const AnimatedSection = ({ children, className = '', delay = 0 }) => {
  const { isVisible, domRef } = useScrollAnimation();
  return (
    <div 
      ref={domRef} 
      className={`transition-all duration-1000 ease-out transform ${isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-12'} ${className}`}
      style={{ transitionDelay: `${delay}ms` }}
    >
      {children}
    </div>
  );
};

const Logo = () => (
  <div className="flex items-center cursor-pointer hover:opacity-95 transition-opacity select-none group">
    <div className="flex flex-col text-[#1a2332] font-black leading-[0.85] text-2xl md:text-3xl tracking-tighter mr-2 transition-transform group-hover:-translate-x-1">
      <span>ЧИО</span>
      <span>ЧИО</span>
    </div>
    <div className="relative w-12 h-12 flex-shrink-0">
      <div className="absolute inset-0 bg-[#DE2B2B] rounded-full shadow-lg group-hover:scale-110 transition-transform"></div>
      <div className="absolute top-1/2 left-1/2 w-9 h-[4px] bg-[#1a2332] transform -translate-x-1/2 -translate-y-1/2 rotate-[-25deg] rounded-full"></div>
      <div className="absolute top-1/2 left-1/2 w-9 h-[4px] bg-[#1a2332] transform -translate-x-1/2 -translate-y-1/2 rotate-[25deg] rounded-full origin-left ml-[-12px]"></div>
    </div>
  </div>
);

export default function App() {
  const [isScrolled, setIsScrolled] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [activeCoords, setActiveCoords] = useState({ lat: 55.159897, lng: 61.402554, zoom: 11 });

  useEffect(() => {
    const handleScroll = () => setIsScrolled(window.scrollY > 20);
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const scrollTo = (id) => {
    const el = document.getElementById(id);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth' });
      setMobileMenuOpen(false);
    }
  };

  const focusLocation = (loc) => {
    setActiveCoords({ lat: loc.lat, lng: loc.lng, zoom: 15 });
  };

  return (
    <div className="min-h-screen bg-[#FDFDFD] text-[#1a2332] font-sans selection:bg-[#DE2B2B] selection:text-white overflow-x-hidden">
      <style>{`
        .custom-scrollbar::-webkit-scrollbar { width: 5px; }
        .custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
        .custom-scrollbar::-webkit-scrollbar-thumb { background: #E2E8F0; border-radius: 10px; }
        .custom-scrollbar::-webkit-scrollbar-thumb:hover { background: #CBD5E1; }
        .map-filter { filter: grayscale(10%) contrast(100%); transition: all 0.6s cubic-bezier(0.4, 0, 0.2, 1); }
        .bento-card { transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); }
        .bento-card:hover { transform: translateY(-8px); box-shadow: 0 20px 40px -15px rgba(0,0,0,0.1); }
      `}</style>

      {/* Navigation */}
      <nav className={`fixed w-full z-50 transition-all duration-500 ${isScrolled ? 'bg-white/90 backdrop-blur-xl shadow-md py-3' : 'bg-transparent py-6'}`}>
        <div className="max-w-7xl mx-auto px-6 flex justify-between items-center">
          <Logo />
          
          <div className="hidden md:flex items-center gap-10 font-bold text-xs uppercase tracking-widest text-slate-500">
            <button onClick={() => scrollTo('services')} className="hover:text-[#DE2B2B] transition-colors">Услуги</button>
            <button onClick={() => scrollTo('promos')} className="hover:text-[#DE2B2B] transition-colors">Акции</button>
            <button onClick={() => scrollTo('features')} className="hover:text-[#DE2B2B] transition-colors">О нас</button>
            <button onClick={() => scrollTo('contacts')} className="hover:text-[#DE2B2B] transition-colors">Карта</button>
            <a href="tel:89193430070" className="flex items-center gap-3 text-[#1a2332] bg-white border-2 border-slate-100 px-6 py-2.5 rounded-full hover:border-[#DE2B2B] hover:shadow-lg transition-all">
              <Phone size={16} className="text-[#DE2B2B]" />
              <span className="text-sm">8 (919) 343-00-70</span>
            </a>
          </div>

          <button className="md:hidden text-[#1a2332]" onClick={() => setMobileMenuOpen(!mobileMenuOpen)}>
            {mobileMenuOpen ? <X size={28} /> : <Menu size={28} />}
          </button>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative pt-40 pb-20 md:pt-60 md:pb-40 overflow-hidden flex items-center min-h-[100vh]">
        <div className="absolute -top-24 -right-24 w-[600px] h-[600px] bg-[#DE2B2B]/5 rounded-full blur-[120px] -z-10 animate-pulse"></div>
        <div className="absolute top-1/2 -left-24 w-[400px] h-[400px] bg-blue-50/50 rounded-full blur-[100px] -z-10"></div>
        
        <div className="max-w-7xl mx-auto px-6 grid md:grid-cols-2 gap-20 items-center w-full">
          <AnimatedSection className="space-y-10 z-10 text-center md:text-left">
            <div className="inline-flex items-center gap-2 px-5 py-2 rounded-full bg-white shadow-sm border border-slate-100 text-[#DE2B2B] text-xs font-bold tracking-[0.2em] uppercase">
              <MapPin size={14} /> Челябинск
            </div>
            <h1 className="text-6xl md:text-[7rem] font-black text-[#1a2332] leading-[0.9] tracking-tighter">
              СТРИЖКИ <br/>
              <span className="text-[#DE2B2B] italic">ОТ 500 ₽</span>
            </h1>
            <p className="text-xl text-slate-500 max-w-lg leading-relaxed font-medium">
              Японские технологии экспресс-обслуживания. <br className="hidden md:block"/>
              Мастерство, скорость и стерильность в каждом движении.
            </p>
            <div className="flex flex-col sm:flex-row gap-5 pt-4 justify-center md:justify-start">
              <button onClick={() => scrollTo('contacts')} className="bg-[#1a2332] hover:bg-[#2a364a] text-white px-10 py-5 rounded-2xl font-bold text-lg transition-all flex items-center justify-center gap-3 group">
                Ближайший салон <ChevronRight size={20} className="group-hover:translate-x-1 transition-transform" />
              </button>
            </div>
          </AnimatedSection>
          
          <AnimatedSection delay={200} className="relative z-10 flex justify-center md:justify-end">
            <div className="relative w-full max-w-md aspect-[4/5] bg-[#1a2332] rounded-[3.5rem] p-1 shadow-2xl overflow-hidden group">
               <div className="absolute inset-0 bg-gradient-to-tr from-[#DE2B2B]/20 to-transparent z-0"></div>
               <div className="h-full w-full rounded-[3.3rem] overflow-hidden bg-slate-800 flex flex-col items-center justify-center p-12 text-center text-white space-y-8 relative z-10 border border-white/5">
                  <Wind size={80} className="text-[#DE2B2B] transition-transform duration-700 group-hover:scale-110 group-hover:rotate-12" />
                  <div className="space-y-2">
                    <h3 className="text-5xl font-black">15 МИНУТ</h3>
                    <p className="text-slate-400 font-bold uppercase tracking-widest text-sm">Среднее время стрижки</p>
                  </div>
                  <div className="h-[1px] w-12 bg-slate-600"></div>
                  <p className="text-slate-300 text-sm leading-relaxed">Система «воздушного мытья» позволяет получить чистую стрижку без использования воды и сушки.</p>
               </div>
            </div>
          </AnimatedSection>
        </div>
      </section>

      {/* Популярные услуги */}
      <section id="services" className="py-32 bg-white">
        <div className="max-w-7xl mx-auto px-6">
          <AnimatedSection className="mb-16 flex flex-col md:flex-row md:items-end justify-between gap-6">
            <div>
              <p className="text-[#DE2B2B] font-bold tracking-[0.3em] uppercase text-xs mb-3">Наш прейскурант</p>
              <h2 className="text-5xl md:text-6xl font-black text-[#1a2332]">Популярные услуги</h2>
            </div>
            <div className="h-[2px] flex-1 bg-slate-50 mb-4 hidden lg:block mx-12"></div>
            <p className="text-slate-400 font-medium max-w-xs text-sm">Фиксированная стоимость позволяет точно планировать расходы</p>
          </AnimatedSection>
          
          <div className="grid md:grid-cols-3 gap-8">
            {[
              { title: "Стрижки", price: "от 500 ₽", desc: "Мужские, женские, детские", icon: <Star />, bg: "bg-slate-50" },
              { title: "Маникюр", price: "от 800 ₽", desc: "Классический и аппаратный", icon: <Sparkles />, bg: "bg-red-50/30" },
              { title: "Окрашивание", price: "от 1600 ₽", desc: "Сложные техники и уход", icon: <Heart />, bg: "bg-slate-50" }
            ].map((s, i) => (
              <AnimatedSection key={i} delay={i * 100} className={`${s.bg} rounded-[2.5rem] p-10 border border-slate-100 bento-card flex flex-col justify-between h-[340px]`}>
                <div className="flex justify-between items-start">
                  <div className="w-14 h-14 bg-white rounded-2xl shadow-sm flex items-center justify-center text-[#DE2B2B]">
                    {s.icon}
                  </div>
                  <div className="px-4 py-1.5 rounded-full bg-white text-[10px] font-black uppercase tracking-wider shadow-sm text-slate-400">Популярно</div>
                </div>
                <div className="space-y-1">
                  <p className="text-slate-500 font-bold uppercase tracking-widest text-[10px]">{s.desc}</p>
                  <h3 className="text-3xl font-black text-[#1a2332]">{s.title}</h3>
                  <div className="pt-4">
                    <span className="text-4xl font-black text-[#DE2B2B]">{s.price}</span>
                  </div>
                </div>
              </AnimatedSection>
            ))}
          </div>
        </div>
      </section>

      {/* Акции */}
      <section id="promos" className="py-32 bg-[#1a2332]">
        <div className="max-w-7xl mx-auto px-6">
          <AnimatedSection className="mb-20">
            <h2 className="text-5xl md:text-6xl font-black text-white text-center">Специальные предложения</h2>
          </AnimatedSection>

          <div className="grid grid-cols-1 md:grid-cols-4 gap-6 auto-rows-[240px]">
            {/* Карточка: Счастливые часы */}
            <AnimatedSection delay={100} className="md:col-span-1 bg-white rounded-[2.5rem] p-8 flex flex-col justify-between bento-card border border-white/10 group">
              <h3 className="text-xl font-black text-[#1a2332] uppercase tracking-tighter leading-tight">Счастливые<br/>часы</h3>
              <div className="flex justify-between items-end">
                <div className="text-[10px] font-black text-slate-400 uppercase tracking-widest">Будни до 12:00</div>
                <Clock size={40} className="text-[#DE2B2B] opacity-20 group-hover:opacity-100 transition-opacity" />
              </div>
            </AnimatedSection>

            {/* Карточка: Копи баллы (Центральная большая) */}
            <AnimatedSection delay={200} className="md:col-span-2 md:row-span-2 bg-[#DE2B2B] rounded-[3.5rem] p-12 text-white relative overflow-hidden group cursor-pointer bento-card">
              <div className="absolute top-10 right-10 opacity-20 transform group-hover:rotate-12 transition-transform duration-700">
                <Gift size={140} />
              </div>
              <div className="flex flex-col h-full">
                <div className="flex-1">
                   <div className="inline-block bg-white/20 backdrop-blur-md px-6 py-2 rounded-full font-bold text-xs uppercase tracking-[0.2em] mb-8">Бонусная программа</div>
                   <h3 className="text-6xl md:text-8xl font-black leading-[0.8] tracking-tighter mb-4">КОПИ<br/>БАЛЛЫ</h3>
                   <p className="text-white/80 font-medium max-w-xs text-lg">Каждая 6-я стрижка в подарок или оплата услуг бонусами.</p>
                </div>
                <button className="self-start mt-8 bg-[#1a2332] text-white px-8 py-4 rounded-2xl font-black uppercase text-xs tracking-widest hover:scale-105 transition-transform">Узнать статус</button>
              </div>
            </AnimatedSection>

            {/* Карточка: Пенсионерам */}
            <AnimatedSection delay={300} className="md:col-span-1 bg-[#232d3d] rounded-[2.5rem] p-8 flex flex-col justify-between bento-card border border-white/5 text-white">
              <h3 className="text-xl font-black uppercase tracking-tighter leading-tight">Стрижка<br/>пенсионерам<br/>со скидкой</h3>
              <div className="text-[10px] font-black text-slate-500 uppercase tracking-widest">При наличии удостоверения</div>
            </AnimatedSection>

            {/* Карточка: Детские стрижки */}
            <AnimatedSection delay={400} className="md:col-span-1 bg-white/5 backdrop-blur-sm rounded-[2.5rem] p-8 flex flex-col justify-between bento-card border border-white/10 text-white group">
              <h3 className="text-xl font-black uppercase tracking-tighter leading-tight text-[#DE2B2B]">Детские<br/>стрижки</h3>
              <div className="flex justify-between items-end">
                <span className="text-3xl font-black">400 ₽</span>
                <div className="w-10 h-10 bg-[#DE2B2B] rounded-full flex items-center justify-center group-hover:rotate-12 transition-transform">
                  <Star size={20} fill="white" />
                </div>
              </div>
            </AnimatedSection>

            {/* Карточка: Скидка 300 */}
            <AnimatedSection delay={500} className="md:col-span-1 bg-[#DE2B2B]/10 rounded-[2.5rem] p-8 flex flex-col justify-between bento-card border border-[#DE2B2B]/20 text-white">
              <h3 className="text-xl font-black uppercase tracking-tighter leading-tight">Скидка 300 ₽<br/>на окрашивание</h3>
              <div className="flex justify-between items-center">
                <div className="text-[10px] font-black text-[#DE2B2B] uppercase tracking-widest">Первый визит</div>
                <Percent size={28} className="text-[#DE2B2B]" />
              </div>
            </AnimatedSection>
          </div>
          <p className="text-center mt-12 text-slate-500 text-xs font-medium uppercase tracking-widest">* Акции в салонах могут отличаться. Уточняйте у администратора.</p>
        </div>
      </section>

      {/* Contacts & Map Section */}
      <section id="contacts" className="py-32 bg-white">
        <div className="max-w-7xl mx-auto px-6">
          <AnimatedSection className="mb-16">
            <h2 className="text-5xl md:text-6xl font-black text-[#1a2332] mb-4">Наши адреса</h2>
            <p className="text-slate-400 font-bold uppercase tracking-widest text-xs">Выберите ближайшую парикмахерскую в Челябинске</p>
          </AnimatedSection>
          
          <div className="bg-slate-50 rounded-[3rem] overflow-hidden shadow-2xl border border-slate-100 flex flex-col lg:flex-row h-auto lg:h-[700px]">
            {/* Address List */}
            <div className="lg:w-1/3 p-8 md:p-12 flex flex-col h-full bg-white relative z-10 border-r border-slate-100">
              <div className="flex items-center gap-5 mb-10 pb-8 border-b border-slate-50">
                <div className="w-14 h-14 bg-red-50 rounded-2xl flex items-center justify-center shrink-0 text-[#DE2B2B] shadow-sm">
                  <Phone size={26} />
                </div>
                <div>
                  <p className="text-slate-400 text-[10px] font-black uppercase tracking-widest mb-1">Запись и вопросы</p>
                  <p className="text-2xl font-black text-[#1a2332] tracking-tighter">8 (919) 343-00-70</p>
                </div>
              </div>
              
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-sm font-black uppercase tracking-widest text-slate-400">Список филиалов</h3>
                <span className="bg-[#DE2B2B] text-white text-[10px] font-black px-3 py-1 rounded-full">{locations.length}</span>
              </div>
              
              <div className="overflow-y-auto pr-2 custom-scrollbar flex-1 space-y-2">
                {locations.map((loc) => (
                  <button 
                    key={loc.id} 
                    onClick={() => focusLocation(loc)}
                    className="w-full text-left p-5 rounded-[1.5rem] bg-slate-50 hover:bg-[#1a2332] hover:text-white transition-all duration-300 group flex items-start gap-4"
                  >
                    <MapPin size={18} className="mt-1 text-[#DE2B2B] shrink-0" />
                    <span className="font-bold text-sm tracking-tight leading-tight">{loc.addr}</span>
                  </button>
                ))}
              </div>
            </div>
            
            {/* Map with Markers */}
            <div className="lg:w-2/3 h-[450px] lg:h-full relative bg-slate-100">
              <iframe 
                src={`https://yandex.ru/map-widget/v1/?ll=${activeCoords.lng}%2C${activeCoords.lat}&z=${activeCoords.zoom}&theme=light&text=Чио+Чио`} 
                className="w-full h-full map-filter border-0 grayscale-[0.3]" 
                title="Карта Челябинска"
                allowFullScreen
              ></iframe>
              
              {/* Overlay Info */}
              <div className="absolute bottom-8 right-8 bg-[#1a2332] text-white p-6 rounded-[2rem] shadow-2xl max-w-[240px] hidden md:block border border-white/10">
                <div className="flex items-center gap-3 mb-3">
                  <div className="w-2 h-2 bg-[#DE2B2B] rounded-full animate-ping"></div>
                  <span className="text-[10px] font-black uppercase tracking-[0.2em]">Мы на карте</span>
                </div>
                <p className="text-xs font-medium text-slate-300 leading-relaxed">Все салоны работают ежедневно с 9:00 до 21:00 без перерывов.</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-[#0c111a] py-20 border-t border-white/5">
        <div className="max-w-7xl mx-auto px-6">
          <div className="flex flex-col md:flex-row justify-between items-center gap-12">
            <div className="bg-white px-8 py-5 rounded-[2rem] shadow-xl transform -rotate-1">
               <Logo />
            </div>
            
            <div className="flex gap-12 text-center md:text-left">
              <div className="space-y-4">
                <p className="text-white font-black text-xs uppercase tracking-[0.3em]">Контакты</p>
                <a href="tel:89193430070" className="block text-2xl font-black text-white hover:text-[#DE2B2B] transition-colors tracking-tighter">8 (919) 343-00-70</a>
                <p className="text-slate-500 text-xs font-bold uppercase tracking-widest">г. Челябинск</p>
              </div>
            </div>
          </div>
          
          <div className="mt-20 pt-10 border-t border-white/5 flex flex-col md:flex-row justify-between gap-6">
            <p className="text-slate-600 text-[10px] font-black uppercase tracking-[0.2em] text-center md:text-left">
              © {new Date().getFullYear()} ЧИО ЧИО. ЯПОНСКИЕ ПАРИКМАХЕРСКИЕ. ВСЕ ПРАВА ЗАЩИЩЕНЫ.
            </p>
            <div className="flex gap-8 justify-center">
              <span className="text-slate-600 text-[10px] font-black uppercase tracking-[0.2em]">Политика конфиденциальности</span>
              <span className="text-slate-600 text-[10px] font-black uppercase tracking-[0.2em]">Оферта</span>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}
