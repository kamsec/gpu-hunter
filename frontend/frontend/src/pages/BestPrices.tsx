
import { useState, useEffect } from 'react'

import { IPrices } from '../components/Interfaces'
import BestPricesFilter from '../components/BestPricesFilter'
import BestPricesTable from '../components/BestPricesTable'

const BestPrices = () => {
  const [prices, setPrices] = useState<IPrices>([])
  const [isLoading, setIsLoading] = useState<boolean>(true)
  const [isError, setIsError] = useState<boolean>(false)
  useEffect(() => {
    window.scrollTo(0, 0)
  }, [])
  return (
    <>
      <div className='grid grid-cols-8'>
        <BestPricesFilter
          setPrices={setPrices}
          setIsLoading={setIsLoading}
          setIsError={setIsError}/>
        <BestPricesTable
          isLoading={isLoading}
          prices={prices}
          isError={isError}/>
      </div>
    </>
  )
}

export default BestPrices
