
import { useState, useEffect, useRef } from 'react'
import { SlArrowUp, SlArrowDown } from 'react-icons/sl'
import { AttentionSeeker } from "react-awesome-reveal";

import useFetch from '../hooks/useFetch'
import { initialProductsNvidia, initialProductsAmd, initialBrands, initialShops } from './Commons'
import { IFilterAccessor, IPrices } from './Interfaces'

import { handleSelectAll, itemsCatalog } from './FilterUtils'

const AllPricesFilter = (
  { pricesToRender, setPricesToRender, setIsLoading, setIsError }:
    {
      pricesToRender: IPrices,
      setPricesToRender: React.Dispatch<React.SetStateAction<IPrices>>,
      setIsLoading: React.Dispatch<React.SetStateAction<boolean>>
      setIsError: React.Dispatch<React.SetStateAction<boolean>>
    }) => {
  const [filterOpen, setfilterOpen] = useState(false);
  const [initialPrices, setInitialPrices] = useState<IPrices>([])

  const [isProductNvidiaCheck, setIsProductNvidiaCheck] = useState<string[]>([]);
  const [isProductsNvidiaCheckAll, setProductsNvidiaCheckAll] = useState(true);

  const [isProductAmdCheck, setIsProductAmdCheck] = useState<string[]>([]);
  const [isProductsAmdCheckAll, setProductsAmdCheckAll] = useState(true);

  const [isBrandCheck, setIsBrandCheck] = useState<string[]>([]);
  const [isBrandsCheckAll, setBrandsCheckAll] = useState(true);

  const [isShopCheck, setIsShopCheck] = useState<string[]>([]);
  const [isShopsCheckAll, setShopsCheckAll] = useState(true);

  const isFirstRun = useRef<boolean>(true);
  const [apiResponse, fetchApi] = useFetch()

  useEffect(() => {
    if (isFirstRun.current) {
      setIsProductNvidiaCheck(initialProductsNvidia);
      setIsProductAmdCheck(initialProductsAmd);
      setIsBrandCheck(initialBrands)
      setIsShopCheck(initialShops)
      fetchPrices({ products: initialProductsNvidia.concat(initialProductsAmd), brands: initialBrands, shops: initialShops })
      isFirstRun.current = false
    }
  }, []);

  const filterListByProperty = (list: IPrices, property: IFilterAccessor, values: Array<String>) => {
    return list.filter(item => values.includes(item[property]));
  }

  const onSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    setfilterOpen(false)
    let newPrices = filterListByProperty(initialPrices, 'shop', isShopCheck)
    newPrices = filterListByProperty(newPrices, 'brand', isBrandCheck)
    newPrices = filterListByProperty(newPrices, 'product', isProductNvidiaCheck.concat(isProductAmdCheck))
    setPricesToRender(newPrices)
    setIsLoading(false)
  }

  const fetchPrices = ({ products, brands, shops }: { products: Array<string>, brands: Array<string>, shops: Array<string> }) => {
    setIsLoading(true)
    const productsString = products.join(',')
    const brandsString = brands.join(',')
    const shopsString = shops.join(',')
    fetchApi(`${import.meta.env.VITE_API_URL}/prices/?product__in=${productsString}&brand__in=${brandsString}&shop__in=${shopsString}`)
  }

  useEffect(() => {
    if (apiResponse.error) {
      setIsError(true)
    } else {
      if (apiResponse.data) {
        // fetch data only at page load, then filter with Szukaj button click
        setInitialPrices(apiResponse.data)
        setPricesToRender(apiResponse.data)
        setIsError(false)
      } else {
        setIsError(true)
      }
    }
  }, [apiResponse.data]);

  // makes loading spinner displayed properly
  const [hasExecuted, setHasExecuted] = useState(false);
  useEffect(() => {
    if (pricesToRender.length > 0 && !hasExecuted) {
      setHasExecuted(true)
      setIsLoading(false)
    }
  }, [pricesToRender]);

  return (
    <div className='col-span-8 w-full md:col-span-3 fixed 2xl:static'>
      <form className={
        (filterOpen ? "flex flex-col w-full " : "hidden ") +
        'bg-gradient-to-br from-black to-gray-900 max-h-[75vh] overflow-y-auto overflow-x-hidden place-items-center 2xl:fixed 2xl:flex 2xl:flex-col 2xl:w-fit 2xl:m-24 2xl:p-3 2xl:rounded-2xl 2xl:bg-gray-900 '}
        onSubmit={onSubmit}>
        <div className='border-b-[1px] border-gray-600'>
          <span className='text-center'>Chip</span>
          {(isProductAmdCheck.length == 0 && isProductNvidiaCheck.length == 0) ?
            <small className="text-red-500 absolute ml-1 whitespace-nowrap">
              <AttentionSeeker effect='shake' duration={200} >Zaznacz przynajmniej 1</AttentionSeeker>
            </small> : null}
          <div className='grid grid-cols-2'>
            <div className='flex flex-col pl-1 border-r-[1px] border-gray-600'>
              <div className='text-center'>Nvidia</div>
              <div className='flex flex-col h-full'>
                <div className='flex-grow grid grid-cols-2 place-items-start'>
                  {itemsCatalog(initialProductsNvidia, setIsProductNvidiaCheck, isProductNvidiaCheck)}
                </div>
                <div className='flex justify-center items-center'>
                  <button type="button" onClick={() => handleSelectAll(setProductsNvidiaCheckAll, isProductsNvidiaCheckAll, setIsProductNvidiaCheck, initialProductsNvidia)}>
                    {(isProductsNvidiaCheckAll ? "Odznacz wszystkie" : "Zaznacz wszystkie")}
                  </button>
                </div>
              </div>
            </div>
            <div className='flex flex-col pl-1'>
              <div className='text-center'>AMD</div>
              <div className='flex flex-col h-full'>
                <div className='flex-grow grid grid-cols-2 place-items-start'>
                  {itemsCatalog(initialProductsAmd, setIsProductAmdCheck, isProductAmdCheck)}
                </div>
                <div className='flex justify-center items-center'>
                  <button type="button" onClick={() => handleSelectAll(setProductsAmdCheckAll, isProductsAmdCheckAll, setIsProductAmdCheck, initialProductsAmd)}>
                    {(isProductsAmdCheckAll ? "Odznacz wszystkie" : "Zaznacz wszystkie")}
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div className='border-b-[1px] border-gray-600'>
          <span className='text-center'>Producent</span>
          {(isBrandCheck.length == 0) ?
            <small className="text-red-500 absolute ml-1 whitespace-nowrap">
              <AttentionSeeker effect='shake' duration={200} >Zaznacz przynajmniej 1</AttentionSeeker>
            </small> : null}
          <div className='grid grid-cols-3 place-items-start'>
            {itemsCatalog(initialBrands, setIsBrandCheck, isBrandCheck)}
          </div>
          <div className='text-right'>
            <button type="button" onClick={
              () => handleSelectAll(setBrandsCheckAll, isBrandsCheckAll, setIsBrandCheck, initialBrands)
            }>{(isBrandsCheckAll ? "Odznacz wszystkie" : "Zaznacz wszystkie")}</button>
          </div>
        </div>
        <div className='border-b-[1px] border-gray-600'>
          <span className='text-center'>Sklep</span>
          {(isShopCheck.length == 0) ?
            <small className="text-red-500 absolute ml-1 whitespace-nowrap">
              <AttentionSeeker effect='shake' duration={200} >Zaznacz przynajmniej 1</AttentionSeeker>
            </small> : null}
          <div className='grid grid-cols-3 place-items-start'>
            {itemsCatalog(initialShops, setIsShopCheck, isShopCheck)}
          </div>
          <div className='text-right'>
            <button type="button" onClick={
              () => handleSelectAll(setShopsCheckAll, isShopsCheckAll, setIsShopCheck, initialShops)
            }>{(isShopsCheckAll ? "Odznacz wszystkie" : "Zaznacz wszystkie")}</button>
          </div>
        </div>
        {(((isProductAmdCheck.length == 0 && isProductNvidiaCheck.length == 0)
          || isBrandCheck.length == 0
          || isShopCheck.length == 0)
          ? (
            <button disabled={true} className='button bg-transparent font-semibold m-2 py-2 px-4 border border-red-500 rounded'>
              Szukaj
            </button>
          ) : (
            <button type="submit" className='button bg-transparent font-semibold hover:bg-gray-800 m-2 py-2 px-4 border border-gray-600 rounded'>
              Szukaj
            </button>
          ))
        }
      </form>
      <div className='w-full fixed flex col-span-8 2xl:hidden'>
        <div className={"w-full border-t-[1px] border-gray-600"}></div>
        <button
          type="button"
          className='
                    button
                    text-center
                    content-center
                    float-right
                    bg-gray-900
                    md:hover:bg-gray-800
                    font-semibold
                    px-4
                    w-32
                    h-8
                    border-b
                    border-l
                    border-gray-600
                    rounded-bl-md'
          onClick={() => { filterOpen ? setfilterOpen(false) : setfilterOpen(true) }}
        >
          <span>{filterOpen ? <SlArrowUp className='mx-auto' /> : <SlArrowDown className='mx-auto' />}</span>
        </button>
      </div>
    </div>
  );
};
export default AllPricesFilter;


