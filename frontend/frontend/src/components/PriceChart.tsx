import React from 'react';
import { ImSpinner2 } from 'react-icons/im';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, TooltipProps } from 'recharts';
import { readable } from './Commons'


/*
const exampleData = [
  {
    timestamp: '03.04',
    rtx3050: 4000,
    rtx3060: 2400,
    rtx3060ti: 2400,
  },
  {
    timestamp: '04.04',
    rtx3050: 4000,
    rtx3060: 2400,
    rtx3060ti: 2400,
  }];
*/

function rainbow(numOfSteps: number, step: number) {
  // This function generates vibrant, "evenly spaced" colours (i.e. no clustering). This is ideal for creating easily distinguishable vibrant markers in Google Maps and other apps.
  // Adam Cole, 2011-Sept-14
  // HSV to RBG adapted from: http://mjijackson.com/2008/02/rgb-to-hsl-and-rgb-to-hsv-color-model-conversion-algorithms-in-javascript
  let r = 0, g = 0, b = 0
  let h = step / numOfSteps
  let i = ~~(h * 6)
  let f = h * 6 - i
  let q = 1 - f
  switch (i % 6) {
    case 0: r = 1; g = f; b = 0; break;
    case 1: r = q; g = 1; b = 0; break;
    case 2: r = 0; g = 1; b = f; break;
    case 3: r = 0; g = q; b = 1; break;
    case 4: r = f; g = 0; b = 1; break;
    case 5: r = 1; g = 0; b = q; break;
  }
  let base = 160 // e.g. 255 - brighter colors, 200 - darker colors
  let c = "#" + ("00" + (~ ~(r * base)).toString(16)).slice(-2) + ("00" + (~ ~(g * base)).toString(16)).slice(-2) + ("00" + (~ ~(b * base)).toString(16)).slice(-2);
  return (c);
}

interface CustomTooltipProps extends TooltipProps<number, string> {
  active?: boolean;
  payload?: any;
  label?: any;
}

const CustomTooltip: React.FC<CustomTooltipProps> = ({ active, payload, label }) => {
  if (active && payload && payload.length) {
    return (
      <div className='bg-primary border-gray-500 border-[1px] rounded-xl px-4 py-2'>
        <p className='text-center'>{label}</p>
        {
          [...payload].reverse().map((item: { name: string, value: string, stroke: string }) =>
            <div key={item.name} className='flex justify-between' style={{ color: item.stroke }}>
              <p className='mr-3'>{readable[item.name]}</p><p>{item.value}</p>
            </div>
          )
        }
      </div>
    );
  }
  return null;
};

const getLargestObjectKeys = (data: Array<Object>) => {
    return Object.keys(data.reduce((acc, curr) => Object.keys(curr).length > Object.keys(acc).length ? curr : acc, {}))
}

const legendReadableFormatter = (value: string): JSX.Element => {
  return <span>{readable[value]}</span>;
};

const PriceChart = ({ data, isLoading, isError }: { data: any, isLoading: boolean, isError: boolean }) => {
  var colorStep = 1

  if (isLoading) {
    return (
      <div className="col-span-8 flex h-[50vh] align-middle items-center justify-center">
        <ImSpinner2 className="animate-spin w-16 h-16 mt-4 mx-auto text-gray-500" />
      </div>
    )
  }

  if (isError) {
    return (
      <div className="col-span-8 flex h-[50vh] align-middle items-center justify-center">
        <div className=" w-36 h-16 mx-auto text-gray-500">Błąd pobierania danych, spróbuj później</div>
      </div>
    )
  }

  return (
    <div className=' mx-auto w-[90vw] h-[60vh]'>
      <ResponsiveContainer width="100%" height="100%">
        <LineChart
          width={500}
          height={300}
          data={data}
          margin={{
            top: 5,
            right: 30,
            left: 20,
            bottom: 5,
          }}
        >
          <CartesianGrid strokeDasharray="12 6" opacity={0.3} />
          <XAxis dataKey="timestamp"/>
          <YAxis />
          <Tooltip content={<CustomTooltip />} wrapperStyle={{ outline: "none" }} cursor={{ stroke: "gray" }} />
          <Legend formatter={legendReadableFormatter} />
          {getLargestObjectKeys(data).slice(1).map((name) => {
            colorStep += 1
            return (
              <Line
                key={name}
                connectNulls
                type="monotone"
                strokeWidth={2}
                dataKey={name}
                dot={false}
                activeDot={{ strokeWidth: 0, r: 4 }}
                stroke={rainbow(getLargestObjectKeys(data).slice(1).length, colorStep)}
              />
            )
          })
          }
        </LineChart>
      </ResponsiveContainer>
    </div>
  )
}

export default PriceChart

