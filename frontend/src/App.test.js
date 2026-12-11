import { act, render, screen } from '@testing-library/react';
import axios from 'axios';
import App from './App';
import { BrowserRouter } from 'react-router-dom';

jest.mock('axios');

test('renders the welcome message', async () => {
  axios.get.mockResolvedValue({ data: { status: 'success', data: [] } });

  await act(async () => {
    render(<App />, { wrapper: BrowserRouter });
  });

  expect(screen.getByText(/Welcome/i)).toBeInTheDocument();
});
