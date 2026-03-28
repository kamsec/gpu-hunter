
import './App.css';
import BestPrices from './pages/BestPrices';
import AllPrices from './pages/AllPrices';
import Navbar from './components/Navbar';
import Footer from './components/Footer';
import Home from './pages/Home';
import Notifications from './pages/Notifications';
import PriceHistory from './pages/PriceHistory';
import Faq from './pages/Faq';
import HowItsMade from './pages/HowItsMade';
import { BrowserRouter, Routes, Route } from 'react-router-dom';

//@ts-ignore
import { Pipeline } from './components/Pipeline.jsx'

import  ScrollToTop from './components/ScrollToTop'

function NotFound() {
  return (
    <div>
      <h1 className="mt-[40vh] font-extrabold text-3xl lg:text-4xl leading-tight text-center mb-4 bg-clip-text text-secondary">
        Strona nie istnieje
      </h1>
    </div>
  );
}

function App() {
  return (
    <BrowserRouter>
      <ScrollToTop />
      <div className='flex flex-col min-h-screen bg-primary text-secondary text-center text-xs tracking-tight sm:text-base sm:tracking-normal'>
        <Navbar/>
        <div className='grow w-full'>
          <div className='flex-col place-items-center '>
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/best_prices" element={<BestPrices />} />
              <Route path="/all_prices" element={<AllPrices />} />
              <Route path="/notifications" element={<Notifications />} />
              <Route path="/howitsmade" element={<HowItsMade />} />
              <Route path="/price_history" element={<PriceHistory />} />
              <Route path="/faq" element={<Faq />} />
              <Route path="*" element={<NotFound />} />
            </Routes>
          </div>
        </div>
        <Footer />
      </div>
    </BrowserRouter>
  );
}

export default App;

