import { useState } from 'react';
import { IPrices } from '../components/Interfaces';

export default function useFetch() {
  const [data, setData] = useState<IPrices>();
  const [error, setError] = useState<Number | undefined>();

  const fetchApi = async (url: string) => {
    await fetch(url)
      .then((response) => {
        if (!response.ok) {
          throw response.status;
        }
        return response.json();
      })
      .then((data) => {
        setData(data);
      })
      .catch((e) => {
        setError(e);
      })
  }
  return [{data, error}, fetchApi] as const;
}

