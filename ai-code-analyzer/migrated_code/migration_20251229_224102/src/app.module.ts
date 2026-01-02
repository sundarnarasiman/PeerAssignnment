import { Module } from '@nestjs/common';
import { TypeOrmModule } from '@nestjs/typeorm';
import { MainControllerController } from './controllers/main-controller.controller';
import { CategoryControllerController } from './controllers/category-controller.controller';
import { StaffControllerController } from './controllers/staff-controller.controller';
import { CategoryServiceService } from './services/category-service.service';
import { StaffServiceService } from './services/staff-service.service';
import { RentalServiceService } from './services/rental-service.service';
import { UserDetailsServiceImplService } from './services/user-details-service-impl.service';
import { InventoryServiceService } from './services/inventory-service.service';
import { ActorServiceService } from './services/actor-service.service';

@Module({
  imports: [
    TypeOrmModule.forRoot({
      type: 'mysql',
      host: process.env.DB_HOST || 'localhost',
      port: parseInt(process.env.DB_PORT) || 3306,
      username: process.env.DB_USERNAME || 'root',
      password: process.env.DB_PASSWORD || '',
      database: process.env.DB_DATABASE || 'sakila',
      entities: [__dirname + '/**/*.entity{.ts,.js}'],
      synchronize: false, // Set to true only in development
    }),
  ],
  controllers: [MainControllerController, CategoryControllerController, StaffControllerController],
  providers: [CategoryServiceService, StaffServiceService, RentalServiceService, UserDetailsServiceImplService, InventoryServiceService, ActorServiceService],
})
export class AppModule {}
