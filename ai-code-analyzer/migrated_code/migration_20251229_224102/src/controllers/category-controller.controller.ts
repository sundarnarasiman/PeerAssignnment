import { Controller, Get, Param } from '@nestjs/common';
import { FilmService } from '../services/film.service';
import { CategoryService } from '../services/category.service';

@Controller('categories')
export class CategoryController {

    constructor(
        private readonly filmService: FilmService,
        private readonly categoryService: CategoryService
    ) {}

    @Get()
    async getCategories() {
        try {
            const allCategories = await this.categoryService.getAllCategories();
            return { allCategories };
        } catch (error) {
            throw new Error('Failed to retrieve categories');
        }
    }

    @Get('details')
    async getCategoryDetails(@Param('id') id: number) {
        try {
            const category = await this.categoryService.getByCategoryId(id);
            const films = await this.filmService.getFilmsByCategory(id);
            return { category, films };
        } catch (error) {
            throw new Error('Failed to retrieve category details');
        }
    }

    async getCategoryById(id: number): Promise<Category> {
        try {
            return await this.categoryService.getByCategoryId(id);
        } catch (error) {
            throw new Error('Failed to retrieve category by ID');
        }
    }
}