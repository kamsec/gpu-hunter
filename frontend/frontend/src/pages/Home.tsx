
import { useEffect, useState, useLayoutEffect } from "react";
import { NavLink } from "react-router-dom";
import { Fade, Slide } from "react-awesome-reveal";


// import gpu1Image from '../images/gpu1.jpg' // nana-dua-A1blvxJxGU0-unsplash.jpg
// import gpu2Image from '../images/gpu2.jpg' // christian-wiediger-KV2vFOYItcY-unsplash.jpg


const Home = () => {
  const [gpu1Loaded, setGpu1Loaded] = useState<boolean>(false)
  const [gpu2Loaded, setGpu2Loaded] = useState<boolean>(false)
  // process.env = {...process.env, ...loadEnv(mode, process.cwd())};

  //useEffect() and useLayoutEffect() cause animations firing on load on mobile
  // window.onbeforeunload = function () {
  //   window.scrollTo(0, 0);
  // }  // todo note that in other pages there different function - is that intentional?
  return (
    <div className='overflow-x-hidden'>
      <div className='col-span-8 2xl:col-span-6 mt-6 place-items-center'>

        {/* <div className='h-[20%] w-full'></div> */}

        <h1 className="mt-[10rem] font-extrabold text-4xl lg:text-8xl leading-tight text-center mb-4 bg-clip-text text-transparent bg-gradient-to-b from-white to-gray-800">
          GPU-HUNTER
        </h1>

        <Fade triggerOnce fraction={0.8}>
          <div className='text-lg lg:text-2xl text-gray-600 font-extrabold pb-8 px-6'>
            Ceny kart graficznych na polskim rynku
          </div>
        </Fade>

        <div className='h-[5%] w-full'></div>

        <div className="w-full flex justify-center">
          <NavLink to='/best_prices'>
            <div className="whitespace-nowrap rounded-md p-[1px] bg-gradient-to-br from-pink-500 to-blue-500 ">
              <button className='button w-36 font-semibold bg-black py-2 px-4 rounded-lg hover:opacity-80'>
                Najniższe ceny
              </button>
            </div>
          </NavLink>
          <div className='w-2'></div>
          <NavLink to='/all_prices'>
            <div className="whitespace-nowrap rounded-md p-[1px] bg-gradient-to-bl from-pink-500 to-blue-500 ">
              <button className='button w-36 font-semibold bg-black py-2 px-4 rounded-lg hover:opacity-80'>
                Wszystkie karty
              </button>
            </div>
          </NavLink>
        </div>
        <div className="w-full flex justify-center mt-2">
          <NavLink to='/notifications'>
            <div className="whitespace-nowrap rounded-md p-[1px] bg-gradient-to-tr from-pink-500 to-blue-500 ">
              <button className='button w-36 font-semibold bg-black py-2 px-4 rounded-lg hover:opacity-80'>
                Powiadomienia
              </button>
            </div>
          </NavLink>
          <div className='w-2'></div>
          <NavLink to='/price_history'>
            <div className="whitespace-nowrap rounded-md p-[1px] bg-gradient-to-tl from-pink-500 to-blue-500 ">
              <button className='button w-36 font-semibold bg-black py-2 px-4 rounded-lg hover:opacity-80'>
                Historia cen
              </button>
            </div>
          </NavLink>
        </div>
      </div>

      <div className='h-[5%] w-full'></div>
{/*
      <Slide direction='left' triggerOnce delay={100}>
        <div className='w-full text-center'>
          <div className='relative'>
            <div className='min-w-3/4 w-3/4 lg:w-2/4 ml-[45%] radialGradient'>
              <div className='bg-gradient-to-r from-blue-700  to-pink-700 text-center contrast-130 mix-blend-overlay rounded-3xl'>
                <img src={gpu1Image}
                  alt='Photo by Nana Dua on Unsplash'
                  className='mix-blend-overlay lazysizes'
                  onLoad={() => { setGpu1Loaded(true) }}></img>
              </div>
            </div>
            <div className='absolute bottom-[40%] left-0 right-[30%] p-4 text-sm lg:text-2xl text-center text-gray-400 bg-gradient-to-r from-gray-800 via-gray-900 opacity-50'>
              Ceny kart z największych polskich sklepów aktualizowane co godzinę
            </div>
          </div>
        </div>
      </Slide>

      <div className='h-24 w-full'></div>

      <Slide direction='right' triggerOnce delay={100}>
        <div className='w-full text-center'>
          <div className='relative'>
            <div className='w-3/4 lg:w-2/4 ml-0 radialGradient'>
              <div className='bg-gradient-to-r from-green-800 to-blue-800 text-center contrast-130 mix-blend-overlay rounded-3xl'>
                <img src={gpu2Image}
                  alt='Photo by Christian Wiediger on Unsplash'
                  className='mix-blend-overlay'
                  onLoad={() => { setGpu2Loaded(true) }}></img>
              </div>
            </div>
            <div className='absolute bottom-[40%] left-[30%] right-0 p-4 text-sm lg:text-2xl text-center text-gray-400 bg-gradient-to-l from-gray-800 via-gray-900 opacity-50'>
              Znajdź kartę graficzną do swojego komputera w najlepszej cenie
            </div>
          </div>
        </div>
      </Slide> */}
    </div>
  )
}

export default Home;
