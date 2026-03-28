import initialDataJson from '../data/initial-data.json'

export const initialProducts = initialDataJson
  .filter(item => item.model === "backend.product")
  .map(item => item.fields.chip)
  .filter((chip): chip is string => typeof chip === "string");

export const initialProductsNvidia = initialDataJson
  .filter(item => item.fields.manufacturer === 'nvidia')
  .map(item => item.fields.chip)
  .filter((chip): chip is string => typeof chip === "string");

export const initialProductsAmd = initialDataJson
  .filter(item => item.fields.manufacturer === 'amd')
  .map(item => item.fields.chip)
  .filter((chip): chip is string => typeof chip === "string");

export const initialBrands = initialDataJson
  .filter(item => item.model === "backend.brand")
  .map(item => item.fields.brand)
  .filter((brand): brand is string => typeof brand === "string");

export const initialShops = initialDataJson
  .filter(item => item.model === "backend.shop")
  .map(item => item.fields.shop)
  .filter((shop): shop is string => typeof shop === "string");

export const productsMsrp = initialDataJson
  .filter(item => item.model === "backend.product")
  //@ts-ignore - I don't want to spend more time on this
  .map(({ fields }) => ({ [fields.chip]: fields.msrp }))
  .reduce((acc, curr) => ({ ...acc, ...curr }), {});

export const readable = initialDataJson.reduce<{ [key: string]: string }>((acc, item) => {
  const fields = item.fields;
  if (fields.brand) acc[fields.brand] = fields.readable;
  if (fields.shop) acc[fields.shop] = fields.readable;
  if (fields.chip) acc[fields.chip] = fields.readable;
  return acc;
}, {});

// https://stackoverflow.com/questions/53519513/in-typescript-how-to-import-json-and-dynamically-lookup-by-key
export function isKeyof<T extends object>(obj: T, possibleKey: keyof any): possibleKey is keyof T {
  return possibleKey in obj;
}

export const readableDateTime = (dateString: string): string => {
  const currentDate = new Date();
  const isDST = currentDate.getTimezoneOffset() < new Date(currentDate.getFullYear(), 0, 1).getTimezoneOffset();
  const offset = isDST ? 2 : 1;

  const date = new Date(Date.parse(dateString) + (offset * 60 * 60 * 1000));
  const year = date.getFullYear()
  const month = date.getMonth() + 1
  const day = date.getDate()
  const hours = date.getHours()

  const formattedDate = `${day < 10 ? '0' + day : day}.${month < 10 ? '0' + month : month}.${year}`;
  const formattedTime = `${hours < 10 ? '0' + hours : hours}:00`;

  return `${formattedDate} ${formattedTime}`
};
