import { Controller, Get } from '@nestjs/common';

@Controller()
export class MainController {

  @Get('/')
  home(): string {
    return 'home';
  }

  @Get('/login')
  login(): string {
    return 'login';
  }

  @Get('/account')
  account(): string {
    return 'account';
  }
}