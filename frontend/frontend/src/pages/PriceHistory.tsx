import { useEffect, useRef, useState } from "react"
import PriceChart from "../components/PriceChart"

import { initialProductsAmd, initialProductsNvidia } from '../components/Commons'
import useFetch from '../hooks/useFetch'
import SelectOneButton  from '../components/SelectOneButton'


const initialProductsNvidiaSeriesRTX3000 = initialProductsNvidia
  .filter(product => product.startsWith('rtx3'))
const initialProductsNvidiaSeriesRTX4000 = initialProductsNvidia
  .filter(product => product.startsWith('rtx4'))
const initialProductsAmdSeriesRX6000 = initialProductsAmd
  .filter(product => product.startsWith('rx6'))
const initialProductsAmdSeriesRX7000 = initialProductsAmd
  .filter(product => product.startsWith('rx7'))



const PriceHistory = () => {
  const isFirstRun = useRef<boolean>(true);
  const [apiResponse, fetchApi] = useFetch()

  const [dateRange, setDateRange] = useState<'week' | 'month' | 'year'>('month')
  const [isLoading, setIsLoading] = useState<boolean>(true)
  const [isError, setIsError] = useState<boolean>(false)

  const [dataNvidiaSeriesRtx3000, setDataNvidiaSeriesRtx3000] = useState<any[]>([])
  const [dataNvidiaSeriesRtx4000, setDataNvidiaSeriesRtx4000] = useState<any[]>([])
  const [dataAmdSeriesRx6000, setDataAmdSeriesRx6000] = useState<any[]>([])
  const [dataAmdSeriesRx7000, setDataAmdSeriesRx7000] = useState<any[]>([])

  useEffect(() => {
    if (isFirstRun.current) {
      fetchPrices(dateRange)
      isFirstRun.current = false
    }
  }, []);

  useEffect(() => {
    fetchPrices(dateRange)
  }, [dateRange]);

  const fetchPrices = (dateRange: 'week' | 'month' | 'year') => {
    setIsLoading(true)
    fetchApi(`${import.meta.env.VITE_API_URL}/price_history/?date_range=${dateRange}`)
  }

  useEffect(() => {
    window.scrollTo(0, 0)
  }, [])

  useEffect(() => {
    if (apiResponse.error) {
      setIsError(true)
    } else {
      if (apiResponse.data) {
        setDataNvidiaSeriesRtx3000(filterKeys(apiResponse.data, initialProductsNvidiaSeriesRTX3000.concat('timestamp')))
        setDataNvidiaSeriesRtx4000(filterKeys(apiResponse.data, initialProductsNvidiaSeriesRTX4000.concat('timestamp')))
        setDataAmdSeriesRx6000(filterKeys(apiResponse.data, initialProductsAmdSeriesRX6000.concat('timestamp')))
        setDataAmdSeriesRx7000(filterKeys(apiResponse.data, initialProductsAmdSeriesRX7000.concat('timestamp')))
        setIsLoading(false)
        setIsError(false)
      }
    }
  }, [apiResponse.data]);


  const filterKeys = (data: any[], keys: string[]): any[] => {
    return data.map(obj => {
      const newObj: any = {};
      Object.keys(obj).forEach(key => {
        if (keys.includes(key)) {
          newObj[key] = obj[key];
        }
      });
      return newObj;
    });
  }

  return (
    <div>
      <div className='col-span-8 2xl:col-span-6 mt-6 place-items-center'>
        <h1 className='mx-6 mt-6 h-14 font-extrabold text-4xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-white to-gray-900'>
          Historia cen</h1>

        <div className='text-xl text-center text-gray-600'>
          Sprawdź jak zmieniały się najniższe ceny
        </div>


        <div className='text-center text-gray-600 mt-8'>
          <SelectOneButton state={dateRange} setState={setDateRange} targetState={'week'} targetText={<p>Tydzień</p>}/>
          <SelectOneButton state={dateRange} setState={setDateRange} targetState={'month'} targetText={<p>Miesiąc</p>}/>
          <SelectOneButton state={dateRange} setState={setDateRange} targetState={'year'} targetText={<p>Rok</p>}/>
        </div>

        <h2 className='mx-6 mt-16 mb-4 font-extrabold text-3xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-green-500 to-green-900'>
          <span>Seria NVIDIA</span> <span className="whitespace-nowrap">RTX 3000</span>
        </h2>
        <PriceChart data={dataNvidiaSeriesRtx3000} isLoading={isLoading} isError={isError}/>

        <h2 className='mx-6 mt-16 mb-4 font-extrabold text-3xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-green-500 to-green-900'>
          <span>Seria NVIDIA</span> <span className="whitespace-nowrap">RTX 4000</span>
        </h2>
        <PriceChart data={dataNvidiaSeriesRtx4000} isLoading={isLoading} isError={isError}/>

        <h2 className='mx-6 mt-16 mb-4 font-extrabold text-3xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-red-500 to-red-900'>
          <span>Seria AMD</span> <span className="whitespace-nowrap">RX 6000</span>
        </h2>
        <PriceChart data={dataAmdSeriesRx6000} isLoading={isLoading} isError={isError}/>

        <h2 className='mx-6 mt-16 mb-4 font-extrabold text-3xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-red-500 to-red-900'>
        <span>Seria AMD</span> <span className="whitespace-nowrap">RX 7000</span>
        </h2>
        <PriceChart data={dataAmdSeriesRx7000} isLoading={isLoading} isError={isError}/>

      </div>
    </div>
  )
}

export default PriceHistory