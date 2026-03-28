
import { useEffect, useState } from 'react'

import { IPrices } from '../components/Interfaces'
import AllPricesFilter from '../components/AllPricesFilter'
import AllPricesTable from '../components/AllPricesTable'

const AllPrices = () => {
  const [pricesToRender, setPricesToRender] = useState<IPrices>([])
  // loading time = fetching data time + rendering time, but with limited render to 50, rendering time is negligible
  const [isLoading, setIsLoading] = useState<boolean>(false)
  const [isError, setIsError] = useState<boolean>(false)
  useEffect(() => {
    window.scrollTo(0, 0)
  }, [])
  return (
    <>
      <div className='grid grid-cols-8'>
        <AllPricesFilter
          pricesToRender={pricesToRender}
          setPricesToRender={setPricesToRender}
          setIsLoading={setIsLoading}
          setIsError={setIsError}/>
        <AllPricesTable
          data={pricesToRender}
          isLoading={isLoading}
          isError={isError}/>
      </div>
    </>
  )
}

export default AllPrices
