
export type IAccessor = 'id' | 'product' | 'brand' | 'shop' | 'price' | 'full_name';

export type IFilterAccessor = Exclude<IAccessor, 'id' | 'price' | 'full_name'>

export type ISortOrder = 'asc' | 'desc'

export interface IColumn {
    accessor: IAccessor,
    sortable: boolean,
    sortbyOrder?: ISortOrder
}
export interface IColumns extends Array<IColumn> { }

export interface IPrice {
    id: number,
    product: string,
    brand: string,
    shop: string,
    price: number,
    full_name: string,
    url: string,
    timestamp: Date,
}
export interface IPrices extends Array<IPrice> { }

