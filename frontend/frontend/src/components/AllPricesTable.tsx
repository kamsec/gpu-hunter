

import { useEffect, useState } from 'react'
import { TbArrowsVertical, TbArrowNarrowUp, TbArrowNarrowDown } from 'react-icons/tb'
import { ImSpinner2 } from 'react-icons/im'

import { IAccessor, ISortOrder, IColumn, IColumns, IPrice, IPrices } from './Interfaces'

import { useSortableTable } from "../hooks/useSortableTable";
import { productsMsrp, readable, isKeyof, readableDateTime } from './Commons'

import SelectOneButton  from './SelectOneButton'

const columns: IColumns = [
  { accessor: "product", sortable: true },
  { accessor: "brand", sortable: true },
  { accessor: "shop", sortable: true },
  { accessor: "price", sortable: true },
  { accessor: "full_name", sortable: true },
]

const AllPricesTable = ({ data, isLoading, isError }:
  {
    data: IPrices,
    isLoading: boolean
    isError: boolean
  }) => {
  const [tableData, handleSorting] = useSortableTable(data, columns);
  const [sortField, setSortField] = useState<IAccessor>("id");
  const [order, setOrder] = useState<ISortOrder>("asc");
  const [renderLimit, setRenderLimit] = useState(100);

  const handleSortingChange = (accessor: IAccessor) => {
    const sortOrder = accessor === sortField && order === "asc" ? "desc" : "asc";
    setSortField(accessor);
    setOrder(sortOrder);
    handleSorting(accessor, sortOrder);
  };

  const placeArrow = (column: IColumn) => {
    return (
    column.sortable ? sortField === column.accessor && order === "asc"
        ? <TbArrowNarrowUp className="text-blue-400"/>
        : sortField === column.accessor && order === "desc"
        ? <TbArrowNarrowDown className="text-blue-400"/>
        : <TbArrowsVertical/>
      : ""
    )
  }



  // workaround to reset sorting on Szukaj. Tried to keep sorting for 4h but gave up - don't spend any more time on this
  useEffect(()=>{
    setSortField("id");
    setOrder("asc");
  }, [data])

  return (
    <div className='col-span-8 2xl:col-span-5 mt-6 place-items-center'>
      <h1 className='mx-6 mt-6 h-14 font-extrabold text-4xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-white to-gray-900'>
          Wszystkie karty</h1>
      <div className='text-lg text-center text-gray-600'>
          Użyj filtrów i sortowania
      </div>
      <div className='text-gray-600 my-4'>
        <span >Znaleziono: {tableData.length} </span>
        <span className="mx-2"> • </span>
        <span >Wyświetlono: </span>
        <span >{tableData.length > renderLimit ? renderLimit : tableData.length}</span>

        <div className='flex flex-row justify-center text-gray-600 mt-2'>
          <SelectOneButton state={renderLimit} setState={setRenderLimit} targetState={100} targetText={<p>100</p>}/>
          <SelectOneButton state={renderLimit} setState={setRenderLimit} targetState={500} targetText={<p>500</p>}/>
          <SelectOneButton state={renderLimit} setState={setRenderLimit} targetState={2000} targetText={<p>2000</p>}/>
        </div>


      </div>
      <div className='flex flex-wrap place-items-center border-b-[1px] border-gray-800 text-center text-gray-600'>
        <div className={'basis-3/12 flex justify-center lg:basis-2/12 py-1 cursor-pointer'}
              onClick={columns[0].sortable ? () => handleSortingChange('product') : ()=>{}}>
          Chip <span className='pt-1'>{placeArrow(columns[0])}</span>
        </div>
        <div className={'basis-3/12 flex justify-center lg:basis-1/12 py-1 cursor-pointer'}
              onClick={columns[1].sortable ? () => handleSortingChange('brand') : ()=>{}}>
          Producent <span className='pt-1'>{placeArrow(columns[1])}</span>
        </div>
        <div className={'basis-3/12 flex justify-center lg:basis-1/12 py-1 cursor-pointer'}
              onClick={columns[2].sortable ? () => handleSortingChange('shop') : ()=>{}}>
          Sklep <span className='pt-1'>{placeArrow(columns[2])}</span>
        </div>
        <div className={'basis-3/12 flex flex-row place-items-center justify-center lg:basis-2/12 py-1 cursor-pointer'}
              onClick={columns[3].sortable ? () => handleSortingChange('price') : ()=>{}}>
          <div className="basis-1/3 text-right pr-1">
            Cena
          </div>
          <span className='pt-1'>{placeArrow(columns[3])}</span>
          <div className="basis-1/3 text-left">
            MSRP
          </div>
        </div>
        <div className={'grow basis-12/12 lg:basis-4/12 flex justify-center py-1 cursor-pointer'}
              onClick={columns[4].sortable ? () => handleSortingChange('full_name') : ()=>{}}>
          Nazwa <span className='pt-1'>{placeArrow(columns[4])}</span>
        </div>
      </div>
      <div>
        { isLoading ?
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
              tableData.slice(0, renderLimit).map((data: IPrice) => {
                if (data?.price && isKeyof(productsMsrp, data.product)) {
                  let msrp = Number(productsMsrp[data.product])
                  let pct_msrp = Math.round(Number(data.price) * 100 / msrp)
                  var pct_msrp_readable = pct_msrp ? pct_msrp.toString() + '%' : ''
                  var msrp_color_class = pct_msrp ? pct_msrp <= 100 ? 'text-green-500 px-1' : 'text-red-500 px-1' : ""
                } else {
                  var pct_msrp_readable = ''
                  var msrp_color_class = ''
                }
                return (
                  <div className='flex place-items-center border-b-[1px] border-gray-800 text-center hover:bg-gray-900' key={data.id}>
                    <div className="flex grow flex-wrap h-14 max-h-14 lg:h-12 lg:max-h-12 lg:text-base place-items-center overflow-hidden">
                      <div className="basis-3/12 lg:basis-2/12 lg:py-1 text-xs sm:text-sm">
                        {isKeyof(readable, data.product) ? readable[data.product] : ''}
                      </div>
                      <div className="basis-3/12 lg:basis-1/12 lg:py-1 text-xs sm:text-sm">
                        {isKeyof(readable, data.brand) ? readable[data.brand] : ''}
                      </div>
                      <div className="basis-3/12 lg:basis-1/12 lg:py-1 text-xs sm:text-sm">
                        {isKeyof(readable, data.shop) ? readable[data.shop] : ''}
                      </div>
                      <div className="basis-3/12 lg:basis-2/12 lg:py-1 text-xs sm:text-sm flex flex-row">
                        <div className="basis-1/2 text-right mr-1">
                          {data.price ? data.price : ''}
                        </div>
                        <div className="basis-1/2 text-left">
                          <span className={'rounded-sm bg-gray-900 ' + msrp_color_class}>{pct_msrp_readable}</span>
                        </div>
                      </div>
                      <div className="basis-12/12 lg:basis-6/12 pl-1 lg:py-1 text-left text-sm tracking-tighter sm:tracking-normal sm:text-base">
                        <a target="_blank" className='hover:text-blue-800 hover:underline' href={data.url}>{data.full_name ? data.full_name : ''}</a>
                      </div>
                    </div>
                  </div>
                )
              })
            )
          )
        }
      </div>
      <div className="text-gray-600 mt-2">Ostatnia aktualizacja: {data.slice(-1)[0] ? readableDateTime(data.slice(-1)[0].timestamp.toString()) : "?" }</div>
    </div>
  );
};

export default AllPricesTable;
