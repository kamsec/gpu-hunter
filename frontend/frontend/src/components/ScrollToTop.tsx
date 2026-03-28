// https://stackoverflow.com/questions/60813961/react-scroll-to-top-on-page-refresh-dont-restore-position/72478740#72478740

import React from "react";
import { useEffect } from "react";
import { useLocation } from "react-router";

const ScrollToTop = () => {
  const location = useLocation();
  useEffect(() => {
    if (!location.hash) {
      window.scrollTo(0, 0);
    }
  }, [location]);

  return (<></>)
};

export default ScrollToTop;