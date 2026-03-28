
import { ImSpinner2 } from 'react-icons/im'

import { initialProducts, productsMsrp, readable, isKeyof, readableDateTime } from '../components/Commons'
import { IPrice, IPrices } from '../components/Interfaces'

const BestPricesTable = (
  { prices, isLoading, isError }:
    {
      prices: IPrices,
      isLoading: boolean,
      isError: boolean
    }
  ) => {
  return (
    <div className='col-span-8 2xl:col-span-6 mt-6 place-items-center'>
      <h1 className='mx-6 mt-6 h-14 font-extrabold text-4xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-white to-gray-900'>
        Najniższe ceny</h1>
      <div className='text-lg text-center text-gray-600'>
        Najkorzystniejsze oferty kart graficznych
      </div>
      <div className="flex place-items-center border-b-[1px] border-gray-800 text-center text-gray-600 mt-6">
        <div className="flex w-[4.7rem] sm:w-[6.5rem] self-stretch items-center min-w-fit grow-0 shrink-0 text-start pl-2 border-r-[1px] border-gray-800">
          Chip
        </div>
        <div className="flex grow flex-wrap place-items-center">
          <div className="basis-2/6 lg:basis-1/6 py-1">Producent</div>
          <div className="basis-2/6 lg:basis-1/6 py-1">Sklep</div>
          <div className="basis-2/6 lg:basis-1/6 py-1 flex flex-row place-items-center">
            <div className="basis-1/2 text-right mr-1">
              Cena
            </div>
            <div className="basis-1/2 text-left">
              MSRP
            </div>
          </div>
          <div className="grow basis-2/6 py-1">Nazwa</div>
        </div>
      </div>
      <div>
        {isLoading ?
          (
            <div className="col-span-8 flex h-[50vh] align-middle items-center justify-center">
              <ImSpinner2 className="animate-spin w-16 h-16 mt-4 mx-auto text-gray-500" />
            </div>
          ) : (
            isError ? (
              <div className="col-span-8 flex h-[50vh] align-middle items-center justify-center">
                <div className=" w-36 h-16 mx-auto text-gray-500">Błąd pobierania danych, spróbuj później</div>
              </div>
            ) : (
              initialProducts.map((product: string) => {
                let price_obj = prices.find((el: IPrice) => el.product === product)
                let brand = price_obj?.brand ? price_obj.brand : ''
                let shop = price_obj?.shop ? price_obj.shop : ''
                let price = price_obj?.price ? price_obj.price : ''

                if (price_obj?.price && isKeyof(productsMsrp, product)) {
                  let msrp = Number(productsMsrp[product])
                  let pct_msrp = Math.round(Number(price) * 100 / msrp)
                  var pct_msrp_readable = pct_msrp ? pct_msrp.toString() + '%' : ''
                  var msrp_color_class = pct_msrp ? pct_msrp <= 100 ? 'text-green-500 px-1' : 'text-red-500 px-1' : ""
                } else {
                  var pct_msrp_readable = ''
                  var msrp_color_class = ''
                }

                return (
                  <div className="flex place-items-center border-b-[1px] border-gray-800 text-center hover:bg-gray-900" key={product}>
                    <div className="flex w-[4.7rem] sm:w-[6.5rem] self-stretch items-center min-w-fit grow-0 shrink-0 text-start pl-2 border-r-[1px] border-gray-800">
                      {isKeyof(readable, product) ? readable[product] : ''}
                    </div>
                    <div className="flex grow flex-wrap h-8 max-h-8 sm:h-12 sm:max-h-12 lg:text-base place-items-center overflow-hidden">
                      <div className="basis-2/6 lg:basis-1/6 lg:py-1">{isKeyof(readable, brand) ? readable[brand] : ''}</div>
                      <div className="basis-2/6 lg:basis-1/6 lg:py-1">{isKeyof(readable, shop) ? readable[shop] : ''}</div>
                      <div className="basis-2/6 lg:basis-1/6 lg:py-1 flex flex-row">
                        <div className="basis-1/2 text-right mr-1">
                          {price ? price : ''}
                        </div>
                        <div className="basis-1/2 text-left">
                          <span className={'rounded-sm bg-gray-900 ' + msrp_color_class}>{pct_msrp_readable}</span>
                        </div>
                      </div>
                      <div className="basis-6/6 lg:basis-3/6 pl-1 lg:py-1 text-left text-xs tracking-tight sm:text-base">
                        <a target="_blank" className='hover:text-blue-800 hover:underline' href={price_obj?.url}>{price_obj?.full_name ? price_obj?.full_name : ''}</a>
                      </div>
                    </div>
                  </div>
                );
              })
            )
          )
        }
      </div>
      <div className="text-gray-600 mt-2">Ostatnia aktualizacja: {prices.slice(-1)[0] ? readableDateTime(prices.slice(-1)[0].timestamp.toString()) : "?"}</div>
    </div>
  )
}

export default BestPricesTable