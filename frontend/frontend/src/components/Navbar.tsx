

import { useState } from "react";
import { NavLink } from "react-router-dom";
import { Turn as Hamburger } from 'hamburger-react'

export function Navbar() {
    const [navbarOpen, setNavbarOpen] = useState<boolean>(false);

    return (
      <>
        <header className="sticky top-0 z-50">
          <nav className="relative flex flex-wrap pb-2 items-center border-b border-b-gray-500 backdrop-blur">
            <div className="container px-4 mx-auto flex flex-wrap items-center justify-between">
              <div className="w-full relative flex justify-between md:w-auto md:static md:block md:justify-start">
                <NavLink to='/' onClick={() =>setNavbarOpen(false)}>
                    <div className='flex justify-center items-center font-bold ml-4 mt-2 text-center text-lg h-full'>
                      <span className='font-extrabold'>GPU-HUNTER</span>
                    </div>
                </NavLink>
                <div className="mt-2 md:hidden">
                  <Hamburger toggled={navbarOpen} toggle={setNavbarOpen} />
                </div>
              </div>
              <div
                className={
                  "md:flex flex-grow " +
                  (navbarOpen ? " flex" : " hidden")
                }
                id="example-navbar-danger"
              >
                <ul className="flex flex-col md:flex-row place-items-center list-none md:mr-0 mx-auto">
                  <li className="nav-item">
                    <div className="px-3 pt-3 flex text-sm uppercase font-bold leading-snug hover:opacity-75">
                        <NavLink to='/best_prices' onClick={() =>setNavbarOpen(false)}>Najniższe ceny</NavLink>
                    </div>
                  </li>
                  <li className="nav-item">
                    <div className="px-3 pt-3 flex text-sm uppercase font-bold leading-snug hover:opacity-75">
                      <NavLink to='/all_prices' onClick={() =>setNavbarOpen(false)}>Wszystkie karty</NavLink>
                    </div>
                  </li>
                  <li className="nav-item">
                    <div className="px-3 pt-3 flex text-sm uppercase font-bold leading-snug hover:opacity-75">
                      <NavLink to='/notifications' onClick={() =>setNavbarOpen(false)}>Powiadomienia</NavLink>
                    </div>
                  </li>
                  <li className="nav-item">
                    <div className="px-3 pt-3 flex text-sm uppercase font-bold leading-snug hover:opacity-75">
                      <NavLink to='/price_history' onClick={() =>setNavbarOpen(false)}>Historia cen</NavLink>
                    </div>
                  </li>
                  <li className="nav-item">
                    <div className="px-3 pt-3 flex text-sm uppercase font-bold leading-snug hover:opacity-75">
                      <NavLink to='/faq' onClick={() =>setNavbarOpen(false)}>FAQ</NavLink>
                    </div>
                  </li>
                </ul>
              </div>
            </div>
          </nav>
        </header>
      </>
    );
  }

export default Navbar

